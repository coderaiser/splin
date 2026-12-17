@test("atob: browser")
def _(t):
    original = glob.atob
    glob.atob = stub()

    atob("hello")

    t.called_with(glob.atob, ["hello"], "should call glob.btoa")
    t.end()

    glob.atob = original
