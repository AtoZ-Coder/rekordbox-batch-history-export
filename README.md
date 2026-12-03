<div align="center">

# 🎧 Rekordbox Stats

**See what you really play.**<br>
Every set from your Rekordbox history, your most played tracks, and clean tracklists to share.

<a href="https://atoz-coder.github.io/rekordbox-batch-history-export/"><img src="https://img.shields.io/badge/OPEN%20THE%20APP-d9472b?style=for-the-badge&logoColor=white" alt="Open the app" height="40"></a>

<sub>Free · Nothing to install · Your files never leave your computer</sub>

<br><br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/stats-dark.png">
  <img src="docs/images/stats-light.png" alt="Rekordbox Stats showing set totals and most played tracks" width="800">
</picture>

</div>

## ✨ What you get

- 📊 **Your stats:** how many sets you've played, your top tracks, artists and genres, favourite BPMs and keys, and how much you repeat yourself
- 🎚️ **Every set:** each Rekordbox history with BPM, key and length for every track
- 🔎 **Every track:** search everything you've ever played and see how often you played it
- 📝 **Tracklists:** download any set, or all of them, as text files ready to paste into a post or a mix description
- 📨 **Read tracklists back:** open a `.zip` of tracklists another DJ sent you and see their stats
- 🔌 **Laptop + USB together:** open both at once and a set that's on both only counts once

## 🚀 How to use it

**1. Close Rekordbox.** It saves your latest sets when it closes.

**2. Open the app:** **[atoz-coder.github.io/rekordbox-batch-history-export](https://atoz-coder.github.io/rekordbox-batch-history-export/)**

**3. Press *Open library file…* and pick your library:**

| Where | Pick this file |
|---|---|
| 🔌 **USB stick** | `PIONEER` › `rekordbox` › `exportLibrary.db` |
| 🍎 **Mac** | `master.db` in your hidden Rekordbox folder: in the file window press <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>G</kbd>, paste `~/Library/Pioneer/rekordbox` and press <kbd>Enter</kbd> |
| 🪟 **Windows** | `master.db`: paste `%APPDATA%\Pioneer\rekordbox` into the file window's address bar and press <kbd>Enter</kbd> |

That's it. Your stats appear in a few seconds.

> [!TIP]
> Press **Open library file…** again to add more: open your laptop's `master.db` **and** your USB's `exportLibrary.db` to see everything in one place.

> [!TIP]
> **Got tracklists from another DJ?** If they sent you the `.zip` from **Export TXT**, open that zip the same way to see their stats. Text files only hold artist and title, so BPM, key and genre stay empty.

> [!CAUTION]
> **USB sticks made with Rekordbox 6 can't be opened directly.** Rekordbox 6 saves sticks in an older format (no `exportLibrary.db` file).
> **Do this instead:** plug the stick in while Rekordbox is open so it copies the stick's play history onto your computer, then open your computer's `master.db`.
> Your Rekordbox 6 **library** (`master.db`) works fine; only Rekordbox 6 USB sticks are affected.

<div align="center">
<table>
<tr>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/sets-dark.png"><img src="docs/images/sets-light.png" alt="Sets: every history with BPM, key and length"></picture></td>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/charts-dark.png"><img src="docs/images/charts-light.png" alt="Charts: top artists and genres"></picture></td>
</tr>
<tr>
<td align="center"><b>Every set</b>, track by track</td>
<td align="center"><b>Top artists, genres</b>, BPM, keys and plays per month</td>
</tr>
</table>
</div>

## ❓ Questions

<details>
<summary><b>Is my Rekordbox library safe?</b></summary>
<br>
Yes. The app only <i>reads</i> the file you pick, inside your own browser. It never changes your library, playlists, cues or USB stick, and nothing is uploaded anywhere.
</details>

<details>
<summary><b>Which Rekordbox versions work?</b></summary>
<br>

| | Works? |
|---|---|
| Rekordbox 7 library (`master.db`) | ✅ |
| Rekordbox 6 library (`master.db`) | ✅ |
| USB stick exported by Rekordbox 7 (`exportLibrary.db`) | ✅ |
| USB stick exported by Rekordbox 6 | ❌ (see the caution above for the workaround) |
| Rekordbox 5 and older | ❌ |
</details>

<details>
<summary><b>My newest set is missing</b></summary>
<br>
Close Rekordbox and open the file again. Rekordbox saves your history when it closes.
</details>

<details>
<summary><b>I can't find <code>master.db</code> on my Mac</b></summary>
<br>
It's in a folder macOS hides. In the file window press <kbd>Cmd</kbd>+<kbd>Shift</kbd>+<kbd>G</kbd>, paste <code>~/Library/Pioneer/rekordbox</code>, press <kbd>Enter</kbd> and pick <code>master.db</code>. Ignore files like <code>master.backup…db</code>.
</details>

<details>
<summary><b>It says the file "isn't a Rekordbox database"</b></summary>
<br>
Make sure you picked <code>master.db</code> or <code>exportLibrary.db</code>, not a backup or another file in the same folder. If it's definitely the right file, you may have a newer Rekordbox than this app knows about. Please <a href="https://github.com/AtoZ-Coder/rekordbox-batch-history-export/issues">open an issue</a>.
</details>

<details>
<summary><b>The same song shows up as two tracks</b></summary>
<br>
Songs are matched by artist + title. If the two files are tagged differently (for example "feat." vs "ft."), they count separately.
</details>

## 💻 Prefer an app on your Mac?

There's also a Mac version that finds your library and USB sticks **automatically** (no file picking) and saves tracklists straight to your Desktop.

<details>
<summary><b>Set up the Mac app</b></summary>
<br>

You need **Python 3.11 or newer**. Get it from [python.org](https://www.python.org/downloads/) if you don't have it.

1. On this page click **Code → Download ZIP**, then unzip it.
2. Double-click **`start.command`**. The first time takes about a minute to set up.
3. Your browser opens with your stats. Plug in a USB stick any time and press **↻ Rescan**.

> [!NOTE]
> If macOS says `start.command` "can't be opened", right-click it → **Open** → **Open**. You only need to do this once.

Prefer the terminal? `git clone https://github.com/AtoZ-Coder/rekordbox-batch-history-export.git`, then run `./start.command`.
</details>

---

<div align="center">
<sub>
<a href="docs/GUIDE.md">Full guide &amp; troubleshooting</a> · <a href="docs/GUIDE.md#how-it-works">For developers</a> · <a href="LICENSE">MIT License</a><br>
Built on <a href="https://github.com/dylanljones/pyrekordbox">pyrekordbox</a>. Not affiliated with AlphaTheta or Pioneer DJ.
</sub>
</div>
