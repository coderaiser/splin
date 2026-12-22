from splin.plugins._library import mover

include, filter, fix = mover(
    {
        ('transformers', 'AutoModelForVision2Seq'): ('transformers', 'AutoModelForImageTextToText'),
    }
)


def report():
    return "Use 'AutoModelForImageTextToText' instead of 'AutoModelForVision2Seq'"
