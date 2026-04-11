import ipynbname

def get_notebook_name():
    return ipynbname.path().stem
