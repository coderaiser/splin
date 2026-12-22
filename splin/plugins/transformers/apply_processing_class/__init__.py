from splin.plugins._library import CALL, can_rename, qualified, rename_keywords

NAMES = {'tokenizer': 'processing_class'}


def report():
    return "Use 'processing_class' instead of 'tokenizer'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES)
            and qualified(path, variables['__a'])
            in ('transformers.Trainer', 'transformers.Seq2SeqTrainer')
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}
