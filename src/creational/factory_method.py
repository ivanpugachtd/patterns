from abc import abstractmethod, ABC
import random


class IButton(ABC):
    @abstractmethod
    def render(self):
        pass

    @abstractmethod
    def on_click(self, data: str):
        pass


class LinuxButton(IButton):
    name = "Linux button"

    def __init__(self) -> None:
        self.on_click_message = None

    def render(self):
        print(f"{self.name}: render method has been executed")

    def on_click(self, message: str | None = None):
        self.on_click_message = message
        print(f"{self.name}: on_click method executed")


class MacButton(IButton):
    name = "Macbook button"

    def __init__(self) -> None:
        self.on_click_message = None

    def render(self):
        print(f"{self.name}: render method has been executed ")

    def on_click(self, message: str):
        self.on_click_message = message
        print(f"{self.name}: on_click method executed")


class Dialog(ABC):
    def render(self):
        button = self.create_button()
        message = "CLICK"
        button.on_click(message)
        button.render()

    @abstractmethod
    def create_button(self) -> IButton:
        pass


class LinuxDialog(Dialog):
    def create_button(self) -> IButton:
        return LinuxButton()


class MacDialog(Dialog):
    def create_button(self) -> IButton:
        return MacButton()


def os_names():
    return random.choice(["linux", "mac"])


def read_config():
    return os_names()


class App:
    def __init__(self) -> None:
        self.dialog = None

    def initialize(self):
        os_name = read_config()
        if os_name == "linux":
            dialog = LinuxDialog()
        elif os_name == "mac":
            dialog = MacDialog()
        else:
            raise Exception("Unknown OS name")

        self.dialog = dialog

    def main(self):
        self.initialize()
        if not self.dialog:
            raise Exception("No dialog provided")

        self.dialog.render()


if __name__ == "__main__":
    app = App()
    app.main()
