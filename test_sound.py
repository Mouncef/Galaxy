import os
import time
import importlib.util


def _select_audio_providers():
    providers = []
    if importlib.util.find_spec("ffpyplayer"):
        providers.append("ffpyplayer")
    if importlib.util.find_spec("pygame"):
        providers.append("pygame")
    providers.append("sdl2")
    return ",".join(dict.fromkeys(providers))


os.environ.setdefault("KIVY_AUDIO", _select_audio_providers())

from kivy.core.audio import SoundLoader
from kivy.resources import resource_find
from kivy.logger import Logger

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(BASE_DIR, "assets", "audio", "begin.wav")

print("PATH =", path, "exists:", os.path.exists(path))

resolved = resource_find(path) or path
print("RESOLVED =", resolved)
sound = SoundLoader.load(resolved)
print("SOUND =", sound)

if sound:
    print("Playing...")
    sound.volume = .25
    sound.play()
    time.sleep(3)  # laisse le temps d'entendre le son
else:
    Logger.warning(f"Audio: impossible de charger {path}")
    print("Impossible de charger le son")
