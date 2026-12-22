def f(command):
    # choose
    match command:
        case 'start':
            start()
        case 'stop':
            stop()
            log()
        case 'wait':
            wait()
        case _:
            help()


match a:
    case 1:
        b()
    case 2:
        c()
    case 3:
        d()
