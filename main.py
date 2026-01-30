class Employee:
    def init(self, name, position):
        self.name = name
        self.position = position

    def display_info(self):
        print(f"сотрудник: {self.name}, должность: {self.position}")


empl = Employee("Халк", "Менеджер")
empl.display_info()
emp = Employee("Тонистарк", "Разработчик")
emp.display_info()


class Book:
    def init(self, name, author, year):
        self.__name = name
        self.__author = author
        self.__year = year

    def display_info(self):
        print(f"название: {self.name}, автор: {self.author}, год выпуска: {self.__year}")

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def author(self):
        return self.__author

    @author.setter
    def author(self, value):
        self.__author = value

    @property
    def year(self):
        return self.__year

    @year.setter
    def year(self, value):
        self.__year = value


book1 = Book("Не знаю", "Ира", 1478)
book1.display_info()
book2 = Book("Моя книга", "я", "неизвестен")
book2.display_info()


class Team:
    def init(self, team_members):
        self.team_members = team_members

    def add_member(self, member):
        self.team_members.append(member)

    def show_team(self):
        for member in self.team_members:
            print(member)