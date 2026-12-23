# LumoraFHD

LumoraFHD is a Full HD (1920×1080) Enigma2 skin developed for OpenBH 6.0 and packaged for OpenBH and OpenViX. It covers the main menus, channel lists, TV guide (EPG), infobars and playback screens. **Lumora Style** comes with the skin. **LumoraEvent** is an optional add-on for programme information and artwork.

In live TV, the main infobar shows what’s on now and next, programme progress, signal and playback format. The TV guide uses your receiver’s EPG data. Supported programme views can show a title card with the programme name and channel picon when artwork is missing. During recording playback, the progress bar can show bookmarks already saved with the recording.

## 1. Install and select LumoraFHD

Download the **LumoraFHD + Lumora Style** IPK from [GitHub Releases](https://github.com/tud2007/Lumora/releases/latest) and install it with your receiver’s local package installer. The **LumoraEvent** IPK is optional.

For command-line installation, log in to your receiver as root and run the command for **LumoraFHD + Lumora Style**. The commands install the packages from the latest GitHub release.

```sh
wget -qO- https://raw.githubusercontent.com/tud2007/Lumora/main/install-skin.sh | sh
```

For **LumoraEvent**, also run the following command.

```sh
wget -qO- https://raw.githubusercontent.com/tud2007/Lumora/main/install-event.sh | sh
```

Restart the Enigma2 GUI, select **LumoraFHD** in your receiver’s skin settings, and confirm the next GUI restart.

## 2. Choose your colors, clock and weather

Open **Plugin browser → Lumora Style**. Use **Up/Down** to select a setting and **Left/Right** to change it. The preview shows the selected layout and colors. Save and restart the GUI when prompted.

- **Color theme** changes the palette across Lumora screens. **Background transparency** controls how much TV shows through the panels. For a custom theme, copy `/etc/enigma2/LumoraStyle/themes/_example.json` to a new `.json` file in the same folder, edit it and restart the GUI.
- **Show clock** lets you place a permanent clock at the top left, center or right. Choose its size and background, or hide it in menus.
- **Show weather on infobar** adds current conditions. Select **Weather location**, press **OK**, search for your city and choose the matching result. Set your preferred **Temperature unit**.

For optional football team themes, download [team_styles.zip](https://raw.githubusercontent.com/tud2007/Lumora/main/team_styles.zip) and extract it into `/etc/enigma2/` on the receiver. The JSON files go in `/etc/enigma2/LumoraStyle/themes/` and the PNGs go in `/etc/enigma2/LumoraStyle/logos/`. Keep the capital letters in `LumoraStyle`. Restart the GUI, then select a team under **Lumora Style → Color theme**.

## 3. Set up the second infobar

Enable the second infobar in your image settings. In **Lumora Style → Second infobar**, choose a layout, save and restart. In live TV, press **OK** twice to open it.

| Layout | What it shows |
| --- | --- |
| Programme details | Current and next programme from the TV guide |
| Extended | Reception, transponder and ECM information where available |
| Extended + EPG | The extended bar with current and next programme details |
| Extended + sensors | The extended bar with receiver readings |
| Extended + bitrate | The extended bar with video and audio bitrate when the service or player provides it |
| Extended + Event | Current programme artwork and details above the extended bar |
| Full-screen event details | A larger artwork and programme view |

The two Event layouts appear when LumoraEvent integration is enabled.

## 4. Choose a channel list

- In **Lumora Style → Channel list**, choose **Standard** for a full-width list or **With mini TV** to keep live video on the right. With LumoraEvent enabled, **With event details** and **With event poster** show cached programme information and artwork.
- On OpenBH 6.0.006, choose **Channel list settings → Channel list design → Horizontal cards** for a horizontal layout, then restart the GUI. Select **Classic** in the same menu to use the vertical layout selected in Lumora Style.
- To show programme artwork in the rows, first enable channel-list picons in your image settings. Then choose **Lumora Style → Channel list pictures → Programme backdrops** where available. Rows use cached backdrops and fall back to the channel picon. The Mini TV window shows live video.

## 5. Set up LumoraEvent (optional)

1. Copy your **API Read Access Token** from your TMDB account. Paste it on its own line in `/etc/enigma2/LumoraEvent/tmdb_api_key`, without the `Bearer` prefix. [TMDB API settings](https://www.themoviedb.org/settings/api)
2. Open **Plugin browser → LumoraEvent**, then press **blue** for **Settings**. Enable **LumoraEvent integration**. Select **Artwork and metadata cache directory** and press **OK** to choose a writable HDD, USB or NAS folder with at least 1 GiB free. Set **TMDB metadata language** and enable the artwork downloads for the views you want to use.
3. Enable **Fetch watched event after zap** for automatic lookups. After you stay on a channel briefly, LumoraEvent can fetch the current and next programme and reuse the results from its cache. This is driven by what you watch, so there’s no automatic bouquet scan. **Fetch selected movies and series** adds lookups while browsing supported streams in compatible channel lists.
4. Save, restart the GUI and select an Event layout in **Lumora Style**. Set **Event background** to **Programme image** for a cached backdrop or **Plain color** for the theme’s background.
5. To test a title, open **LumoraEvent** and press **green** for **Fetch current event**. If the result is missing or incorrect, press **yellow** for **Search title**, edit the title if needed and select the correct result. Your manual choice takes priority over the automatic match.

## Common questions

- **Why are the Event layouts missing?** Install LumoraEvent, enable its integration in **Settings**, and restart the GUI before reopening Lumora Style.
- **Why do I still see a picon or title card?** Artwork depends on a TMDB match and which downloads you enabled. The TV guide can still show the receiver’s programme information. Channel-list backdrops come from the artwork cache. **Mini TV** is the option for live video.
- **Can I choose different languages for menus and programme information?** Lumora’s translated menus follow the receiver language. **TMDB metadata language** is a separate setting for downloaded information.
- **How do I return to my previous skin?** Select it in the receiver’s skin settings and restart the GUI. You can then remove the LumoraFHD IPK in the package manager. LumoraEvent can be removed separately.

This product uses the TMDB API but is not endorsed or certified by TMDB.
