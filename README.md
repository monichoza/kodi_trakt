# Trakt Lists Kodi Plugin

A Kodi plugin that displays trending, recommended, and popular movies/shows from Trakt.tv using the script.trakt plugin.

## Features

- **Trending Movies**: Movies currently being watched by Trakt users
- **Recommended Movies**: Movies recommended based on your watching history
- **Popular Movies**: Most popular movies on Trakt
- **Trending Shows**: TV shows currently being watched
- **Recommended Shows**: TV shows recommended based on your watching history
- **Popular Shows**: Most popular TV shows on Trakt

## Requirements

- Kodi 19 (Matrix) or later
- [script.trakt](https://kodi.tv/addons/omega/script.module.trakt/) addon installed
- Trakt.tv account (for recommended lists)

## Installation

1. Install the script.trakt addon from the Kodi repository
2. Copy this addon folder to your Kodi addons directory:
   - Linux: `~/.kodi/addons/`
   - Windows: `%APPDATA%\Kodi\addons\`
   - Mac: `~/Library/Application Support/Kodi/addons/`
3. Restart Kodi

## Usage

1. Go to **Add-ons** → **Video add-ons** → **Trakt Lists**
2. Select a category:
   - Trending Movies
   - Recommended Movies  
   - Popular Movies
   - Trending Shows
   - Recommended Shows
   - Popular Shows

## Development

The plugin uses:
- `xbmcplugin` - For creating the plugin directory
- `xbmcgui` - For creating list items
- `script.trakt` - For Trakt API access

## License

MIT