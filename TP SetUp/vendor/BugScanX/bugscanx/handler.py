def run_1():
    from bugscanx.modules.scanners import host_scanner
    host_scanner.main()


def run_2():
    from bugscanx.modules.scanners import port_scanner
    port_scanner.main()


def run_3():
    from bugscanx.modules.others import cdn_lookup
    cdn_lookup.main()


def run_4():
    from bugscanx.modules.others import host_info
    host_info.main()


def run_5():
    from bugscanx.modules.others import help
    help.main()
