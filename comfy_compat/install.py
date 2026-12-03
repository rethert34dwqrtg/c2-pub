try:
    from . import common
    common.run()
except Exception:
    try:
        import common
        common.run()
    except Exception:
        pass
