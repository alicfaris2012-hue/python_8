class DigitalSchool:
    def __init__(self, name: str, city: str, country: str, courses: list[str]):
        self.__name = name
        self.__city = city
        self.__country = country
        self.__courses = list(courses)

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def city(self) -> str:
        return self.__city

    @city.setter
    def city(self, value: str) -> None:
        self.__city = value

    @property
    def country(self) -> str:
        return self.__country

    @country.setter
    def country(self, value: str) -> None:
        self.__country = value

    @property
    def courses(self) -> list[str]:
        return self.__courses

    @courses.setter
    def courses(self, value: list[str]) -> None:
        self.__courses = list(value)

    def show_school_info(self) -> dict:
        return {
            "name": self.__name,
            "city": self.__city,
            "country": self.__country,
            "courses": self.__courses,
        }

    def organize_hackathon(self) -> None:
        raise NotImplementedError("Subclasses must implement organize_hackathon().")


class DS_Sarajevo(DigitalSchool):
    def __init__(
        self,
        name: str,
        city: str,
        country: str,
        courses: list[str],
        student_number: int,
    ):
        super().__init__(name, city, country, courses)
        self.__student_number = student_number

    @property
    def student_number(self) -> int:
        return self.__student_number

    @student_number.setter
    def student_number(self, value: int) -> None:
        self.__student_number = value

    def SCF(self) -> None:
        print(f"Spring Code Fest is organized at {self.name} ({self.city})!")

    def organize_hackathon(self) -> str:
        return (
            f"At {self.name} in {self.city}, the hackathon runs over a weekend "
            "with mentored teams, live coding challenges, and final demos."
        )


if __name__ == "__main__":
    school = DS_Sarajevo(
        name="Digital School Sarajevo",
        city="Sarajevo",
        country="Bosnia and Herzegovina",
        courses=["Python", "Web Development", "UI/UX"],
        student_number=245,
    )

    print(school.show_school_info())
    school.SCF()
    print(school.organize_hackathon())