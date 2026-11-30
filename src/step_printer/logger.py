from rich import print

current = 1

def reset_current_step():
    global current
    current = 1

def step(text, config=None):
    global current

    if config is not None and not isinstance(config, dict):
        raise TypeError("Config must be a dictionary")

    with_step = config['with_step'] if config is not None and 'with_step' in config else True
    status = config['status'] if config is not None and 'status' in config else 'info'

    inside_bracket_text = current if with_step else '-'
    text_color = color(status)

    print(text_color['start'] + ("[" + str(inside_bracket_text) + "] ") + text + text_color['end'])

    if with_step:
        current += 1

def color(status):
    statuses = {
        'info': {'start': '[blue]', 'end': '[/blue]'},
        'success': {'start': '[green]', 'end': '[/green]'},
        'warning': {'start': '[yellow]', 'end': '[/yellow]'},
        'error': {'start': '[red]', 'end': '[/red]'},
    }
    return statuses[status] if status in statuses else {'start': '[blue]', 'end': '[/blue]'}
