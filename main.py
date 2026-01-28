class Worker:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Project:
    def __init__(self, title, budget):
        self.title = title
        self.budget = budget
        self.workers = []
        self.spent = 0

    def add_worker(self, w):
        self.workers.append(w)
        self.spent += w.salary

    def info(self):
        return f"{self.title} | Byudjet: {self.budget} | Sarf: {self.spent}"


proj = Project("Uy qurish", 50000000)

while True:
    print("\n1.Ishchi 2.Qo‘shish 3.Hisobot 0.Exit")
    c = input(">>> ")

    if c == "1":
        proj.add_worker(Worker(input("Ism: "), int(input("Maosh: "))))
    elif c == "2":
        proj.add_worker(Worker("Usta", 2000000))
    elif c == "3":
        print(proj.info())
    elif c == "0":
        break
