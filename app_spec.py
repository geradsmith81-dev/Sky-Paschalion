"""Sky Paschalion's settings for sharedcore (the app's identity stays in the app's own modules)."""
from sharedcore.appspec import AppSpec

SPEC = AppSpec(
    app='Sky Paschalion', slug='skypaschalion', prefix='SKYPASCHALION', port=8514,
    install_folder='SkyPaschalion', data_folder='SkyPaschalion',
    icon=r'assets\paschalion_icon.ico', shortcut='Sky Paschalion.lnk',
    clear_title='stored data',
)
