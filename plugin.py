# -*- coding: utf-8 -*-
"""
Kodi plugin for displaying Trakt.tv lists (trending, recommended, popular)
Uses script.trakt for API access
"""

import sys
import xbmc
import xbmcplugin
import xbmcgui
import trakt
from trakt.movies import Movie
from trakt.shows import Show

# Plugin constants
BASE_URL = sys.argv[0]
HANDLE = int(sys.argv[1])

# Trakt lists categories
CATEGORIES = {
    'movies': {
        'trending': 'Trending Movies',
        'recommended': 'Recommended Movies',
        'popular': 'Popular Movies'
    },
    'shows': {
        'trending': 'Trending Shows',
        'recommended': 'Recommended Shows',
        'popular': 'Popular Shows'
    }
}


def get_url(action, media_type, list_type):
    """Build plugin URL with parameters"""
    return '{0}?action={1}&media_type={2}&list_type={3}'.format(
        BASE_URL, action, media_type, list_type
    )


def create_list_item(media, media_type):
    """Create a Kodi list item from a Trakt media object"""
    if media_type == 'movies':
        title = media.title
        year = media.year
        rating = getattr(media, 'rating', None)
        overview = getattr(media, 'overview', '')
        poster = getattr(media, 'images', {}).get('poster', [])
        if poster:
            poster = poster[0] if poster else ''
        else:
            poster = ''
    else:  # shows
        title = media.title
        year = getattr(media, 'first_aired', None)
        if year:
            year = year.year
        else:
            year = None
        rating = getattr(media, 'rating', None)
        overview = getattr(media, 'overview', '')
        poster = getattr(media, 'images', {}).get('poster', [])
        if poster:
            poster = poster[0] if poster else ''
        else:
            poster = ''

    # Build list item
    list_item = xbmcgui.ListItem(label=title)
    list_item.setInfo('video', {
        'title': title,
        'year': year,
        'plot': overview,
        'rating': rating
    })
    
    if poster:
        list_item.setArt({'poster': poster, 'thumb': poster})
    
    return list_item


def get_movie_list(list_type):
    """Get the requested movie list from Trakt"""
    if list_type == 'trending':
        return trakt.movies.trending_movies(limit=50)
    elif list_type == 'recommended':
        return trakt.movies.get_recommended_movies(limit=50)
    elif list_type == 'popular':
        return trakt.movies.popular(limit=50)
    return []


def get_show_list(list_type):
    """Get the requested show list from Trakt"""
    if list_type == 'trending':
        return trakt.shows.trending_shows(limit=50)
    elif list_type == 'recommended':
        return trakt.shows.get_recommended_shows(limit=50)
    elif list_type == 'popular':
        return trakt.shows.popular(limit=50)
    return []


def show_main_menu():
    """Display the main menu with category options"""
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'movies', 'trending'), 
                                xbmcgui.ListItem(label='Trending Movies'), True)
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'movies', 'recommended'), 
                                xbmcgui.ListItem(label='Recommended Movies'), True)
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'movies', 'popular'), 
                                xbmcgui.ListItem(label='Popular Movies'), True)
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'shows', 'trending'), 
                                xbmcgui.ListItem(label='Trending Shows'), True)
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'shows', 'recommended'), 
                                xbmcgui.ListItem(label='Recommended Shows'), True)
    xbmcplugin.addDirectoryItem(HANDLE, get_url('list', 'shows', 'popular'), 
                                xbmcgui.ListItem(label='Popular Shows'), True)
    
    xbmcplugin.endOfDirectory(HANDLE)


def show_media_list(media_type, list_type):
    """Display the requested media list"""
    try:
        if media_type == 'movies':
            items = get_movie_list(list_type)
        else:
            items = get_show_list(list_type)
        
        if not items:
            xbmcgui.Dialog().notification('Trakt Lists', 'No items found', xbmcgui.NOTIFICATION_INFO)
            xbmcplugin.endOfDirectory(HANDLE)
            return
        
        # Get category title
        category_title = CATEGORIES.get(media_type, {}).get(list_type, list_type)
        
        for media in items:
            list_item = create_list_item(media, media_type)
            # Store media info for playback
            url = get_url('play', media_type, list_type)
            list_item.setProperty('IsPlayable', 'false')
            xbmcplugin.addDirectoryItem(HANDLE, url, list_item, False)
        
        xbmcplugin.setPluginCategory(HANDLE, category_title)
        xbmcplugin.endOfDirectory(HANDLE)
        
    except Exception as e:
        xbmcgui.Dialog().notification('Trakt Lists', 'Error: ' + str(e), xbmcgui.NOTIFICATION_ERROR)
        xbmcplugin.endOfDirectory(HANDLE)


def router(params):
    """Route requests to appropriate handler"""
    if not params:
        show_main_menu()
        return
    
    action = params.get('action', '')
    media_type = params.get('media_type', '')
    list_type = params.get('list_type', '')
    
    if action == 'list':
        show_media_list(media_type, list_type)
    else:
        show_main_menu()


if __name__ == '__main__':
    # Parse query parameters
    params = {}
    if len(sys.argv) > 2:
        query = sys.argv[2][1:]  # Remove leading '?'
        if query:
            for param in query.split('&'):
                if '=' in param:
                    key, value = param.split('=', 1)
                    params[key] = value
    
    router(params)