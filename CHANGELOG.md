# Changelog

Release history for LumoraFHD, its bundled Lumora Style plugin, and the optional LumoraEvent plugin.

## 2.1.0 (prepared for GitHub)

- Added separate one-line installers for LumoraFHD with Lumora Style and for LumoraEvent. Each installs its IPK from GitHub Releases.
- Added update checks in Lumora Style. After you confirm an update, the updater downloads and verifies the IPK before installing it.
- Updated the Movie Player and Media Player layouts with a shared playback infobar, clearer playback controls, and support for displaying existing recording bookmarks on the progress bar.
- Added title cards for supported EPG and event views when artwork is missing. Cached artwork can also appear on supported playback screens.

## 2.0.0 (22 December 2026)

- Added translations for the receiver’s supported languages. The initial translations were generated with AI.
- Added **Extended + bitrate** as a second-infobar option.
- Added cached TMDB backdrops to supported channel-list rows, with channel picons as the fallback. Enable channel-list picons in the receiver settings and select **Programme backdrops** in Lumora Style.
- Added automatic cleanup of expired LumoraEvent cache entries, with a default retention of 30 days.
- Redesigned the Lumora Style settings screen.

## 1.3.0 (19 December 2026)

- Added **Horizontal cards** under OpenBH’s channel-list design settings. **Classic** remains the default.
- Added a channel-list layout with an event poster, selectable in Lumora Style.
- Added the **Slate Light** color theme and basic styling for DmxcsaMonitor.
- Refined font sizes, spacing, and screen alignment.

## 1.2.0 (4 December 2026)

- Added scrolling text for long titles.
- Redesigned the second-infobar row that displays ECM information.
- Reworked the Lumora Style and LumoraEvent previews.
- Improved LumoraEvent cache handling.

## 1.1.0 (29 November 2026)

- Adjusted font sizes in event details and menus for better readability.

## 1.0.0 (28 November 2026)

- Introduced optional LumoraEvent with TMDB programme information, ratings, posters, and backdrops.
- Added background lookups for watched programmes, manual title search, and a local cache for reusing results.
- Expanded channel-list and second-infobar layouts to show event details and artwork.

## 0.2.0 (15 November 2026)

- Added second-infobar layouts with ECM information and receiver sensors. The EPG layout remained the default.
- Added missing OpenViX screen layouts and adjusted font sizes.

## 0.1.0 (first public beta)

- Introduced LumoraFHD for OpenBH 6.0 with Full HD layouts for menus, channel lists, EPG, infobars, and playback.
- Included Lumora Style with selectable color themes, custom JSON themes, transparency, a permanent clock, and infobar weather.
- Offered optional football team themes in a separate archive.

