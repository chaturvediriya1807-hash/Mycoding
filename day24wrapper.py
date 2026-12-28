def activity_logger(func):
    def wrapper():
        print("Activity started")

        func()

        print("Activity completed")
    return wrapper


@activity_logger
def check_balance():
    print("Balance: 5000")


@activity_logger
def transfer_money():
    print("Money transferred")


check_balance()
transfer_money()