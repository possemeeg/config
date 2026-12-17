from configparser import ConfigParser

_config = None

def init_config(appconfigfile):
    global _config
    _config = ConfigParser()
    _config.read(appconfigfile)

def get_config(sect=None, val=None):
    global _config
    if not _config:
        raise RuntimeError('Call init_config before calling get_config')
    return (_config if not sect
            else _config[sect] if not val
            else _config[sect][val])

