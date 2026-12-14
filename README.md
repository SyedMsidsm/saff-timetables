# Saff timetables

The files the [Saff prayer reminder app](https://github.com/SyedMsidsm/Prayer) downloads: the official Bhatkal months, and which app version is newest. Everything here is public, and every phone reads it from the `main` branch.

## Publishing a new month

1. In Saff: **Timetables → Add → photo**, photograph the sheet, and check every flagged cell against the paper.
2. On that timetable's card, tap **Send to family** and get the `.prtt` file onto this computer.
3. In this folder:

   ```
   git pull
   python publish.py path/to/file.prtt
   git add -A
   git commit -m "New month"
   git push
   ```

Phones look every few hours. People with automatic downloads get it quietly; everyone else using the official timetable is asked to update.

To **correct** a published month, fix it in the app, send it again and run the same steps. The script raises its revision so phones replace their copy.

## Announcing a new app version

After the new release is downloadable, edit `app` in `index.json`:

- `versionCode`: the new version's `versionCode`
- `url`: where to download it (`https` only)
- `urgent`: `true` reminds every three hours and removes the "Later" button; `false` asks once per app open and sends one quiet notification a day

Raise `versionCode` only after the download works, or people are sent to nothing.
