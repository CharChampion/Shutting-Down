def shutdown():
    print("Shutting Down.")
def abort():
    print("Aborting Shutdown.")
def something():
    print("Sorry.")
a = str(input("Enter `yes` or `no` for shutdown: "))
if a == "yes":
    shutdown()
elif a == "no":
    abort()
else:
    something()