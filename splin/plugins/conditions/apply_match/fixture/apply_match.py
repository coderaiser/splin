def f(command):
    # choose
    if command == 'start':
        start()
    elif command == 'stop':
        stop()
        log()
    elif command == 'wait':
        wait()
    else:
        help()


if a == 1:
    b()
elif a == 2:
    c()
elif a == 3:
    d()
