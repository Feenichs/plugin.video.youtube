# -*- coding: utf-8 -*-
"""
Passes plugin://plugin.video.youtube/<path>?<query> on to
plugin://plugin.video.youtube.tv/<path>?<query>.

Playback (Kore, Player.Open, other add-ons) is resolved to the target URL, and
Kodi resolves that plugin URL in turn. Folders are opened in the target add-on.
"""

import sys

import xbmc
import xbmcgui
import xbmcplugin

TARGET = 'plugin.video.youtube.tv'
SOURCE = 'plugin.video.youtube'


def _target_url():
    base = sys.argv[0]
    query = sys.argv[2] if len(sys.argv) > 2 else ''
    prefix = 'plugin://' + SOURCE
    path = base[len(prefix):] if base.startswith(prefix) else '/'
    return 'plugin://' + TARGET + (path or '/') + query


def _is_playback(url):
    return '/play/' in url or 'action=play' in url


def run():
    url = _target_url()
    handle = int(sys.argv[1]) if len(sys.argv) > 1 else -1
    xbmc.log('[{0}] redirect -> {1}'.format(SOURCE, url), xbmc.LOGINFO)

    if handle < 0:
        xbmc.executebuiltin('RunPlugin({0})'.format(url))
        return

    if _is_playback(url):
        xbmcplugin.setResolvedUrl(handle, True, xbmcgui.ListItem(path=url))
        return

    xbmcplugin.endOfDirectory(handle, succeeded=False, cacheToDisc=False)
    xbmc.executebuiltin('Container.Update({0},replace)'.format(url))


run()
