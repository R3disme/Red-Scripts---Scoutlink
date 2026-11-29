# NO: Laget fra scripts.yaml av tools/build.py. Endre YAML-filen, ikke denne filen.
# SV: Skapad från scripts.yaml av tools/build.py. Ändra YAML-filen, inte den här filen.
# DA: Lavet ud fra scripts.yaml af tools/build.py. Ret YAML-filen, ikke denne fil.
# EN: Generated from scripts.yaml by tools/build.py. Edit the YAML, not this file.
use strict;
use warnings;
use utf8;
use Irssi;
use JSON::PP;
use POSIX ();

our $VERSION = '__VERSION__';
our %IRSSI = (
    authors     => 'ScoutLink Scandinavia',
    name        => 'scoutlink',
    description => 'ScoutLink ChanOp tools',
    license     => 'AGPL-3.0',
);

my $DATA = JSON::PP->new->decode(<<'__JSON__');
__DATA__
__JSON__

my %pending;
my %replied;

sub lang_now {
    my $l = Irssi::settings_get_str('scoutlink_lang');
    return exists $DATA->{languages}{$l} ? $l : $DATA->{default_language};
}

sub t {
    my ($key, $lang) = @_;
    my $text = $DATA->{menu}{$lang // lang_now()}{$key};
    $text =~ s/\{minutes\}/$DATA->{kickban}{minutes}/g;
    return $text;
}

sub msg_t {
    my ($key, %v) = @_;
    my $text = $DATA->{messages}{lang_now()}{$key};
    for my $k (keys %v) { $text =~ s/\{$k\}/$v{$k}/g; }
    return $text;
}

sub say_me { Irssi::print("ScoutLink: $_[0]"); }

sub code {
    my ($c) = @_;
    return undef unless defined $c;
    return $c if exists $DATA->{languages}{$c};
    for my $l (keys %{ $DATA->{languages} }) {
        return $l if $DATA->{languages}{$l}{short} eq $c;
    }
    return undef;
}

sub find_by {
    my ($list, $id) = @_;
    for my $it (@$list) { return $it if $it->{id} eq $id; }
    return undef;
}

sub fill {
    my ($text, $nick, $chan) = @_;
    $text =~ s/\{nick\}/$nick/g;
    $text =~ s/\{chan\}/$chan/g;
    return $text;
}

sub send_cmd { my ($server, $line) = @_; $server->command($line); }

sub kick {
    my ($server, $chan, $nick, $text) = @_;
    send_cmd($server, "MSG ChanServ KICK $chan $nick $text");
}

sub ban_now {
    my ($server, $chan, $nick, $kind, $text, $minutes, $userhost) = @_;
    my ($user, $host) = split /\@/, $userhost, 2;
    my $mask = $kind eq 'ident' ? "*!$user\@$host" : "*!*\@$host";
    send_cmd($server, "MODE $chan +b $mask");
    kick($server, $chan, $nick, $text);
    return unless $minutes > 0;
    my $tag = $server->{tag};
    Irssi::timeout_add_once($minutes * 60 * 1000, sub {
        my $s = Irssi::server_find_tag($tag);
        $s->command("MODE $chan -b $mask") if $s;
    }, undef);
}

sub kickban {
    my ($server, $chan, $nick, $kind, $text, $minutes) = @_;
    $minutes = $DATA->{kickban}{minutes} unless defined $minutes;
    my $c = $server->channel_find($chan);
    my $n = $c ? $c->nick_find($nick) : undef;
    if ($n && $n->{host} && $n->{host} =~ /\@/) {
        ban_now($server, $chan, $nick, $kind, $text, $minutes, $n->{host});
        return;
    }
    $pending{ $server->{tag} . "\t" . lc $nick } = [$chan, $nick, $kind, $text, $minutes];
    $server->send_raw("USERHOST $nick");
}

sub on_302 {
    my ($server, $data) = @_;
    my (undef, $list) = split / :/, $data, 2;
    return unless defined $list;
    my $hit = 0;
    for my $entry (split ' ', $list) {
        my ($nick, $rest) = split /=/, $entry, 2;
        next unless defined $rest;
        $nick =~ s/\*$//;
        my $job = delete $pending{ $server->{tag} . "\t" . lc $nick };
        next unless $job;
        ban_now($server, @$job, substr($rest, 1));
        $hit = 1;
    }
    Irssi::signal_stop() if $hit;
}

sub parse_minutes {
    my ($w) = @_;
    return 0 if $w =~ /^(perm|permanent|0)$/i;
    return $w + 0 if $w =~ /^\d+$/ && $w > 0;
    return undef;
}

sub timed_ban {
    my ($server, $chan, $nick, $word, $rid) = @_;
    my $minutes = parse_minutes($word);
    return usage() unless defined $minutes;
    my $lang = lang_now();
    my $end = $DATA->{endings}{$lang}{ban};
    my $text = $end;
    if (length $rid) {
        my $r = find_by($DATA->{reasons}, $rid) or return usage();
        $text = fill($r->{kick}{$lang}, $nick, $chan) . " ( $end )";
    }
    if ($minutes == 0) {
        my $c = $server->channel_find($chan);
        return say_me(msg_t('ban_perm_ops')) unless $c && $c->{chanop};
    }
    return kickban($server, $chan, $nick, 'ident', $text, $minutes);
}

sub quick_list {
    my $lang = lang_now();
    my $ci = 0;
    for my $cat (@{ $DATA->{quickchat}{$lang} }) {
        $ci++;
        my $ii = 0;
        Irssi::print("  $ci $cat->{category}: " . join(', ', map { ++$ii . "=$_->{label}" } @{ $cat->{items} }));
    }
}

sub warn_user {
    my ($server, $r, $lang, $nick, $chan) = @_;
    my $body = fill($r->{warn}{$lang}, $nick, $chan);
    my $end = $DATA->{endings}{$lang}{rules};
    if ($r->{warn_pm}) {
        send_cmd($server, "MSG $nick $body ( $end )");
    } else {
        send_cmd($server, "MSG $chan $nick - $body ( $end )");
    }
}

sub usage {
    say_me("$VERSION: " . msg_t('help'));
    Irssi::print("  /w<reason><lang> <nick>   /k<reason><lang> <nick>   /kb<reason><lang> <nick>   /kbh<reason><lang> <nick>");
    Irssi::print("  /wo<lang> /ko<lang> /kbo<lang> /kbho<lang> <nick> <text>");
    Irssi::print("  /wc<id> /kc<id> <nick>   /sl start <lang> <nr> <nick>   /sl op|deop|voice|devoice <nick>");
    Irssi::print("  /slban <nick> <minutes|perm> [reason-id]   /sl quick [<lang>] <category> <nr>");
    Irssi::print("  /sl update   /sl autoreply   /sl lang <" . join('|', sort keys %{ $DATA->{languages} }) . ">   /sl version");
    Irssi::print("  " . msg_t('reasons') . ": " . join(', ', map { $_->{id} } @{ $DATA->{reasons} }));
    Irssi::print("  " . msg_t('langs') . ": " . join(', ', map { "$_ ($DATA->{languages}{$_}{short})" } sort keys %{ $DATA->{languages} }));
    Irssi::print("  wc/kc: " . join(', ', map { $_->{id} } @{ $DATA->{wrong_channel} }));
}

sub run {
    my ($server, $witem, @a) = @_;
    my $chan = ($witem && $witem->{type} eq 'CHANNEL') ? $witem->{name} : '';
    return usage() unless @a;
    my $act = lc shift @a;
    if ($act eq 'update') { return check_update(1); }
    if ($act eq 'version') { return say_me($VERSION); }
    if ($act eq 'autoreply') {
        my $on = !Irssi::settings_get_bool('scoutlink_autoreply');
        Irssi::settings_set_bool('scoutlink_autoreply', $on);
        return say_me(t('autoreply') . ' = ' . t($on ? 'on' : 'off'));
    }
    if ($act eq 'lang') {
        my $l = code($a[0]) or return usage();
        Irssi::settings_set_str('scoutlink_lang', $l);
        return say_me(t('language') . ' = ' . $DATA->{languages}{$l}{label});
    }
    return say_me('/connect') unless $server && $server->{connected};
    if ($act =~ /^(op|deop|voice|devoice)$/ && @a) {
        return send_cmd($server, 'MSG ChanServ ' . uc($act) . " $chan $a[0]");
    }
    if ($act =~ /^(warn|kick|kb|kbh)$/ && @a >= 3) {
        my ($r, $lang, $nick) = (find_by($DATA->{reasons}, $a[0]), code($a[1]), $a[2]);
        return usage() unless $r && $lang;
        return warn_user($server, $r, $lang, $nick, $chan) if $act eq 'warn';
        my $body = fill($r->{kick}{$lang}, $nick, $chan);
        return kick($server, $chan, $nick, "$body ( $DATA->{endings}{$lang}{rules} )") if $act eq 'kick';
        return kickban($server, $chan, $nick, $act eq 'kb' ? 'ident' : 'host', "$body ( $DATA->{endings}{$lang}{ban} )");
    }
    if ($act =~ /^(warno|kicko|kbo|kbho)$/ && @a >= 3) {
        my ($lang, $nick) = (code($a[0]), $a[1]);
        my $reason = join(' ', @a[2 .. $#a]);
        return usage() unless $lang && length $reason;
        return send_cmd($server, "MSG $chan $nick - $reason ( $DATA->{endings}{$lang}{rules} )") if $act eq 'warno';
        return kick($server, $chan, $nick, "$reason ( $DATA->{endings}{$lang}{rules} )") if $act eq 'kicko';
        return kickban($server, $chan, $nick, $act eq 'kbo' ? 'ident' : 'host', "$reason ( $DATA->{endings}{$lang}{ban} )");
    }
    if ($act =~ /^(wc|kc)$/ && @a >= 2) {
        my ($w, $nick) = (find_by($DATA->{wrong_channel}, $a[0]), $a[1]);
        return usage() unless $w;
        return send_cmd($server, "MSG $chan $nick - " . fill($w->{say}, $nick, $chan)) if $act eq 'wc';
        return kick($server, $chan, $nick, fill($w->{kick}, $nick, $chan));
    }
    if ($act eq 'ban' && @a >= 2) {
        return timed_ban($server, $chan, $a[0], $a[1], $a[2] // '');
    }
    if ($act eq 'quick') {
        return quick_list() if @a < 2;
        my $lang = @a > 2 ? (code($a[0]) or return usage()) : lang_now();
        my ($ci, $ii) = @a > 2 ? @a[1, 2] : @a[0, 1];
        my $cat = $DATA->{quickchat}{$lang}[$ci - 1] or return usage();
        my $item = $cat->{items}[$ii - 1] or return usage();
        (my $out = $item->{text}) =~ s/\{chan\}/$chan/g;
        return send_cmd($server, "MSG $chan $out");
    }
    if ($act eq 'start' && @a >= 3) {
        my $lang = code($a[0]) or return usage();
        my $map = $DATA->{starters}{$lang};
        my @keys = @{ $DATA->{starter_order}{$lang} };
        my $text = $map->{ $keys[$a[1] - 1] // '' } // return usage();
        return send_cmd($server, "MSG $chan $a[2], " . fill($text, $a[2], $chan));
    }
    usage();
}

sub alias {
    my ($name, $prefix, $takes_text) = @_;
    Irssi::command_bind($name, sub {
        my ($args, $server, $witem) = @_;
        my @w = split ' ', $args;
        return usage() if !@w || ($takes_text && @w < 2);
        run($server, $witem, @$prefix, @w);
    }, 'ScoutLink');
}

sub on_private {
    my ($server, $msg, $nick) = @_;
    my $ar = $DATA->{autoreply};
    return unless $ar->{enabled} && Irssi::settings_get_bool('scoutlink_autoreply');
    return if $msg =~ /^\x01/;
    my $key = $server->{tag} . "\t" . lc $nick;
    return if $replied{$key} || grep { lc $_ eq lc $nick } @{ $ar->{exempt} };
    $replied{$key} = 1;
    for my $line (@{ $ar->{lines} }) {
        (my $out = $line) =~ s/\{nick\}/$nick/g;
        $server->command("MSG $nick $out");
    }
}

sub version_num {
    my ($v) = @_;
    $v //= '';
    $v =~ s/^\s*v//;
    my @p = (split(/\./, $v), 0, 0, 0);
    return sprintf('%05d%05d%05d', map { /^(\d+)/ ? $1 : 0 } @p[0 .. 2]);
}

# NO: Henter i en egen prosess, så irssi ikke fryser mens nettet er tregt.
# EN: Downloads in a child process, so irssi does not freeze on a slow network.
sub fetch {
    my ($url, $done) = @_;
    pipe(my $r, my $w) or return $done->(undef);
    my $pid = fork();
    return $done->(undef) unless defined $pid;
    if (!$pid) {
        close $r;
        my $body;
        eval {
            require HTTP::Tiny;
            if (HTTP::Tiny->can_ssl) {
                my $res = HTTP::Tiny->new(timeout => 20, agent => 'ScoutLink-irssi')->get($url);
                $body = $res->{content} if $res->{success};
            } elsif (open(my $c, '-|', 'curl', '-fsSL', '--max-time', '20', $url)) {
                # NO: Uten IO::Socket::SSL kan ikke Perl hente https, så vi bruker curl.
                # EN: Without IO::Socket::SSL Perl cannot fetch https, so use curl.
                local $/;
                my $out = <$c>;
                $body = $out if close($c);
            }
        };
        print $w (defined $body ? "OK\n$body" : "ERR\n");
        close $w;
        POSIX::_exit(0);
    }
    close $w;
    Irssi::pidwait_add($pid);
    my $buf = '';
    my $tag;
    $tag = Irssi::input_add(fileno($r), Irssi::INPUT_READ, sub {
        my $n = sysread($r, my $chunk, 65536);
        if ($n) { $buf .= $chunk; return; }
        Irssi::input_remove($tag);
        close $r;
        my ($state, $body) = split /\n/, $buf, 2;
        $done->(($state // '') eq 'OK' ? $body : undef);
    }, undef);
}

sub script_path { return Irssi::get_irssi_dir() . '/scripts/scoutlink.pl'; }

sub check_update {
    my ($manual) = @_;
    fetch("$DATA->{base_url}/version.txt", sub {
        my ($latest) = @_;
        if (!defined $latest || $latest !~ /\d/) {
            say_me(t('update_failed')) if $manual;
            return;
        }
        $latest =~ s/\s+//g;
        if (version_num($latest) gt version_num($VERSION)) {
            if ($manual || $DATA->{update_mode} eq 'auto') {
                install_update($latest);
            } else {
                say_me(msg_t('update_ready', new => $latest, old => $VERSION));
            }
        } elsif ($manual) {
            say_me("$VERSION: " . t('up_to_date'));
        }
    });
}

sub install_update {
    my ($latest) = @_;
    fetch("$DATA->{base_url}/scoutlink.pl", sub {
        my ($body) = @_;
        if (!defined $body || $body !~ /our %IRSSI/) {
            say_me(msg_t('update_broken'));
            return;
        }
        my $path = script_path();
        if (open(my $fh, '>:raw', "$path.tmp")) {
            print $fh $body;
            close $fh;
            rename("$path.tmp", $path);
            say_me(msg_t('updated', new => $latest));
            Irssi::timeout_add_once(500, sub { Irssi::command('script load scoutlink') }, undef);
        } else {
            say_me(msg_t('update_broken'));
        }
    });
}

Irssi::settings_add_str('scoutlink', 'scoutlink_lang', $DATA->{default_language});
Irssi::settings_add_bool('scoutlink', 'scoutlink_autoreply', $DATA->{autoreply}{enabled} ? 1 : 0);

Irssi::command_bind('sl', sub {
    my ($args, $server, $witem) = @_;
    run($server, $witem, split ' ', $args);
}, 'ScoutLink');

for my $lang (keys %{ $DATA->{languages} }) {
    my $s = $DATA->{languages}{$lang}{short};
    for my $r (@{ $DATA->{reasons} }) {
        my $id = $r->{id};
        alias("w$id$s", ['warn', $id, $lang]);
        alias("k$id$s", ['kick', $id, $lang]);
        alias("kb$id$s", ['kb', $id, $lang]);
        alias("kbh$id$s", ['kbh', $id, $lang]);
    }
    alias("wo$s", ['warno', $lang], 1);
    alias("ko$s", ['kicko', $lang], 1);
    alias("kbo$s", ['kbo', $lang], 1);
    alias("kbho$s", ['kbho', $lang], 1);
}
alias('slban', ['ban'], 1);
for my $w (@{ $DATA->{wrong_channel} }) {
    alias("wc$w->{id}", ['wc', $w->{id}]);
    alias("kc$w->{id}", ['kc', $w->{id}]);
}
for my $sc (@{ $DATA->{shortcuts} }) {
    my ($action, $text) = ($sc->{action}, $sc->{text});
    Irssi::command_bind($sc->{name}, sub {
        my ($args, $server, $witem) = @_;
        return unless $witem && $witem->{type} eq 'CHANNEL';
        (my $out = $text) =~ s/\{chan\}/$witem->{name}/g;
        $witem->command(($action eq 'me' ? 'ME ' : 'SAY ') . $out);
    }, 'ScoutLink');
}

Irssi::signal_add('event 302', \&on_302);
Irssi::signal_add('message private', \&on_private);
Irssi::timeout_add($DATA->{update_hours} * 3600 * 1000, sub { check_update(0) }, undef);
Irssi::timeout_add_once(30 * 1000, sub { check_update(0) }, undef);
say_me("$VERSION " . msg_t('loaded_cmd'));
