from agio.core.plugins import base_app_launcher_plugin as bp


class Equalizer3DApplicationPlugin(bp.DccApplicationPlugin):
    """3D Equalizer application plugin"""
    name = 'equalizer3d_app'
    app_name = 'equalizer3d'
    app_mode = 'default'
    app_groups = {'equalizer'}
    app_icon = 'equalizer3d/icons/3de.png'
    app_executable_file = 'bin/3DE4'
    linux_ext = '.bin'
    version_required = False
