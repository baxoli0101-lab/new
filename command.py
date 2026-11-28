class TV:
    def __init__(self):
        self.volume = 0

    def turn_on(self):
        print('Ovoz yoqildi')

    def turn_off(self):
        print('O‘chirildi')

    def volume_up(self):
        self.volume += 1
        print('Ovoz:', self.volume)


class Command:
    def __init__(self, tv):
        self.tv = tv

    def execute(self):
        pass


class RemoteControl:
    def press(self, command):
        command.execute()


class TurnOnCommand(Command):
    def execute(self):
        self.tv.turn_on()


class TurnOffCommand(Command):
    def execute(self):
        self.tv.turn_off()


class VolumeUpCommand(Command):
    def execute(self):
        self.tv.volume_up()


tv = TV()
remote = RemoteControl()

remote.press(TurnOnCommand(tv))
remote.press(VolumeUpCommand(tv))
remote.press(TurnOffCommand(tv))
