from splin.plugins._library import CALL, can_rename, qualified, rename_keywords

NAMES = {
    'evaluation_strategy': 'eval_strategy',
    'no_cuda': 'use_cpu',
    'per_gpu_train_batch_size': 'per_device_train_batch_size',
    'per_gpu_eval_batch_size': 'per_device_eval_batch_size',
    'push_to_hub_token': 'hub_token',
}


def report():
    return "Use the new names of 'TrainingArguments'"


def match():
    return {
        CALL: lambda variables, path: (
            can_rename(path.node.args, NAMES)
            and qualified(path, variables['__a'])
            in ('transformers.TrainingArguments', 'transformers.Seq2SeqTrainingArguments')
        )
    }


def replace():
    return {CALL: lambda _variables, path: rename_keywords(path.node.args, NAMES)}
