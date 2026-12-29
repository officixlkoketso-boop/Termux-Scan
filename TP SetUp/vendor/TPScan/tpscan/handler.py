def run_1():
    from tpscan.modules.scanners import host_scanner
    host_scanner.main()


def run_2():
    from tpscan.modules.scanners import port_scanner
    port_scanner.main()


def run_3():
    from tpscan.modules.others import cdn_lookup
    cdn_lookup.main()


def run_4():
    from tpscan.modules.others import host_info
    host_info.main()


def run_5():
    from tpscan.modules.others import help
    help.main()
