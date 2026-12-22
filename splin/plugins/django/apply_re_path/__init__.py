from splin.plugins._library import mover

include, filter, fix = mover({('django.conf.urls', 'url'): ('django.urls', 're_path')})


def report():
    return "Use 're_path()' instead of 'url()'"
