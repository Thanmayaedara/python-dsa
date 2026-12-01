class Task:
    high_alert = False
    def __init__(self, title, done=False, priority=3):
        self.title = title
        self.done = done
        self.priority = priority

    def complete(self):
        self.done = True

    def __repr__(self):
        return f"Task Title-{self.title} Priority-{self.priority} Done-{self.done} Alert-{self.high_alert}"



if __name__ == "__main__":
    t = Task('Print')
    t.complete()
    print(t)
    t.high_alert = True

    t2 = Task('Write')
    t2.complete()
    print(t2)
    print(t2.high_alert)