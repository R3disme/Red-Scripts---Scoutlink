# ScoutLink Scripts - How to use ScoutLink

This installer is version 0.0.8 · [Open the download page](https://github.com/R3disme/Red-Scripts---Scoutlink/releases/latest) · [Norsk](no.md) · [Dansk](da.md) · [Svenska](sv.md)

<a id="features"></a>

## Features

- **Ban for a chosen time**: 5 minutes, 30 minutes, 1 hour, 24 hours, a custom time or permanent (ops only).
- **Quick chat**: ready-made greetings, rules, help, encouragement and goodbyes, said in the channel with one click.
- **Right-click menu on every nick**: warn, kick and ban for 10 minutes, always with a link to the rules.
- **Four languages**: Danish, Norwegian, Swedish and English. Under *Other language* you send the message in the language the person writes in.
- **Wrong channel**: send someone to the right language channel (#english, #deutsch, #scandinavia (no) and more) with a message in their own language.
- **Start a chat**: friendly questions about camp, food, hikes and badges that get quiet people talking.
- **Two kinds of ban**: just the person (`*!ident@host`) or the whole address (`*!*@host`) if they come back with a new name. The ban removes itself.
- **Own reason**: type your own text when none of the reasons fit.
- **Short commands** for fast typists, for example `/wcapse Ola` or `/kbspame Ola`, plus `/rules` or `/safety` to remind everyone of the rules.
- **ChanServ in one click**: op, deop, voice and devoice.
- **IRCop menu** (turn it on in the settings): modes, SAJoin/SAPart, Sanick, Nicklock, flood and user limits, topic lock and more.
- **Auto reply**: a friendly answer when someone sends you a private message, pointing them to the channel or #help.
- **Updates itself**: checks for a new version once a day and asks before updating. Your settings are kept.
- **Works in mIRC, ZoiteChat/HexChat and HexDroid**, with an installer for Windows and Linux, or one line you paste into mIRC.
- **Practise without sending**: the installer shows what would happen in the channel without sending anything.

<a id="support"></a>

## Support level

| Client | Level | Runs on |
|---|---|---|
| [Woggle](../install/en.md#woggle) | 💎 Diamond (test) | Windows, Linux |
| [mIRC](../install/en.md#mirc) | 🥇 Gold | Windows |
| [ZoiteChat / HexChat](../install/en.md#zoitechat-hexchat) | 🥇 Gold | Windows, Linux |
| [HexDroid](../install/en.md#hexdroid) | 🥈 Silver | Android |
| [WeeChat](../install/en.md#weechat) | 🥈 Silver | Linux, macOS |
| [irssi](../install/en.md#irssi) | 🥈 Silver | Linux, macOS |
| [Halloy](../install/en.md#halloy) | 🥉 Bronze | Windows, Linux, macOS |

- 💎 **Diamond**: Everything in Gold, with ScoutLink built into the client itself: flags on messages that break the rules, phone alerts (ntfy) and a switch to use ChanServ for everything. Private test version.
- 🥇 **Gold**: Right-click menu, every command, ban before kick, auto reply, and the script updates itself.
- 🥈 **Silver**: Every command, ban before kick, auto reply and updates, but no right-click menu.
- 🥉 **Bronze**: Warn, kick, wrong channel, Start a chat and ChanServ as short commands. No ban and no auto reply, and you update it yourself.

## What do you want to do?

- [Warn someone](#warn)
- [Kick someone](#kick)
- [Keep someone out for 10 minutes](#ban)
- [Ban for a chosen time](#bantime)
- [Quick chat](#quickchat)
- [Send someone to the right channel](#wrong)
- [Get the channel talking](#chat)
- [Go faster with commands](#commands)
- [Change language, IRCop and auto reply](#settings)
- [Keep the script up to date](#update)
- [Use ScoutLink on your phone](#phone)
- [Install in mIRC without a program](#mirc-line)

<a id="warn"></a>

## Warn someone

1. Right-click the nick in the nick list.
2. Choose ScoutLink, then Warn.
3. Pick the reason. The warning is sent in the channel with a link to the rules.

![Warn someone](images/01-warn.png)

<a id="kick"></a>

## Kick someone

1. Right-click the nick, choose ScoutLink and Kick.
2. Pick the reason. ChanServ kicks the person with that reason.
3. Reason not listed? Choose Own reason and type it.

![Kick someone](images/02-kick.png)

<a id="ban"></a>

## Keep someone out for 10 minutes

1. Right-click, choose ScoutLink and Ban 10 min.
2. Pick the reason. The person is banned and kicked.
3. The ban is removed by itself after 10 minutes. Back with a new name? Use Whole address.

![Keep someone out for 10 minutes](images/03-ban.png)

<a id="bantime"></a>

## Ban for a chosen time

1. Right-click, choose ScoutLink and Ban (pick a time). Choose 5 minutes, 30 minutes, 1 hour or 24 hours, then the reason.
2. Custom time lets you type the number of minutes. Permanent only shows if you are an op in the channel.
3. Prefer commands? Type `/slban Ola 30 spam` (nick, minutes or `perm`, and optionally a reason). HexDroid has 5, 10, 30, 60, 1440 and perm. Halloy has no ban, use another client for that.

> 📷 *Screenshot of the Ban (pick a time) menu coming.*

<a id="quickchat"></a>

## Quick chat

1. Right-click, choose ScoutLink and Quick chat.
2. Pick a category (Greetings, Rules, Help, Keep chatting or Goodbye) and then the message. It is said in the channel you are in.
3. Without a menu: `/sl quick` shows the list, and `/sl quick 1 2` says message 2 in category 1. In Halloy they are named like `/qe1_1`.

> 📷 *Screenshot of the Quick chat menu coming.*

<a id="wrong"></a>

## Send someone to the right channel

1. Right-click, choose ScoutLink, Warn and Wrong channel.
2. Pick the channel for their language, for example #english.
3. They get a message in their own language telling them where to go.

![Send someone to the right channel](images/04-wrong-channel.png)

<a id="chat"></a>

## Get the channel talking

1. Right-click someone who is quiet, choose ScoutLink and Start a chat.
2. Pick a topic, for example Camping or Food.
3. You ask them a friendly question in the channel.

![Get the channel talking](images/05-start-chat.png)

<a id="commands"></a>

## Go faster with commands

1. Type action + reason + language + nick, for example /wcapse Ola.
2. Action: w = warn, k = kick, kb = ban, kbh = ban whole address.
3. Language: d = Danish, n = Norwegian, s = Swedish, e = English. Own reason: /koe Ola text.

![Go faster with commands](images/06-commands.png)

<a id="settings"></a>

## Change language, IRCop and auto reply

1. Right-click a nick, choose ScoutLink and Settings.
2. Choose Language to change the language of the menu and messages.
3. Turn the IRCop menu and Auto reply on or off. Your choices are kept when updating.

![Change language, IRCop and auto reply](images/07-settings-en.png)

<a id="update"></a>

## Keep the script up to date

1. The script checks for a new version once a day.
2. When a new version is out you are asked to update. Press Yes.
3. Want to check right now? Type /sl update.

![Keep the script up to date](images/08-update.png)

<a id="phone"></a>

## Use ScoutLink on your phone

1. Install HexDroid and download scoutlink.hex from the download page.
2. In HexDroid: tap the menu, Scripts and Import file, and choose scoutlink.hex.
3. Type /sl and the nick in a channel to open the panel with buttons.

> 📷 *HexDroid screenshot coming.*

<a id="mirc-line"></a>

## Install in mIRC without a program

1. Open the download page and copy the mIRC line. No .exe is needed, so Windows shows no warning.
2. Paste the line into mIRC and press Enter. You need mIRC 7.56 or newer.
3. Wait until it says ScoutLink OK. Choose language and IRCop under ScoutLink, Settings.

![Install in mIRC without a program](images/10-mirc-line.png)
