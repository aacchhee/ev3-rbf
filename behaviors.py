"""Small building blocks for the catalog missions.

A @command records literal actions. A @brick_method reads the brick at run time.
Each family uses the logical wiring in its original lesson.
"""

from methods import wheel_method
from model_base import rock, travel
from robot import brick_method, command


def _axis(robot, port, degrees, limit):
    robot.motor(port, degrees=travel(degrees, limit), speed=15 if degrees > 0 else -15)


class Load:
    @brick_method
    def lift_on_contact(self, degrees=45):
        if self.pressed():
            self.lift(degrees)


class Sort:
    @brick_method
    def bin_number(self):
        return (0, 0, 1, 2, 3, 4, 0, 0)[self.color()]

    @brick_method
    def sort_if_home(self):
        if self.pressed():
            slot = self.bin_number()
            if slot == 1:
                self.sort_bin(1)
            elif slot == 2:
                self.sort_bin(2)
            elif slot == 3:
                self.sort_bin(3)
            elif slot == 4:
                self.sort_bin(4)


class Balance:
    @brick_method
    def tipping(self, rate=15):
        return abs(self.gyro_rate()) > rate


class Pet:
    @brick_method
    def greet(self):
        if self.pressed():
            self.stretch()
        elif self.color() > 1:
            self.nod()


class Arm:
    @brick_method
    def at_home(self):
        return self.pressed() and self.reflection() >= 32

    @brick_method
    def lift_object(self, degrees=20):
        if self.at_home():
            self.grasp()
            self.elbow(degrees)


class Tracks:
    @wheel_method
    def remote_step(self):
        key = self.remote()
        if 0 < key and key <= 8:
            speed = (0, 20, -20, 20, -20, 20, 20, 20, -20)[key]
            turn = (0, -100, -100, 100, 100, 0, -200, 200, 0)[key]
            self.drive(0.2, speed=speed, turn=turn)


class Grab(Tracks):
    @brick_method
    def grip_on_contact(self):
        if self.pressed():
            self.close_claw()


class Storm(Tracks):
    @brick_method
    def tool_if_clear(self, direction=1):
        if not self.pressed():
            self.cycle_tool(direction)


class Snake:
    @brick_method
    def slither_if_clear(self, threshold=30):
        if self.proximity() >= threshold:
            self.slither(15)


class Scorpion:
    @brick_method
    def react(self):
        if self.pressed():
            self.snap()
        elif self.remote() == 5:
            self.crawl(15)


class Carrier:
    @command
    def attachment(self, degrees=20):
        _axis(self, "A", degrees, 90)


class Escape:
    @brick_method
    def bumped(self):
        return self.pressed(1) or self.pressed(2)


class Front:
    @brick_method
    def clear_ahead(self, mm=200):
        distance = self.distance_mm()
        return distance > mm and distance < 2550


class Bumper:
    @wheel_method
    def retreat_on_contact(self, degrees=45):
        if self.pressed():
            self.drive(degrees=degrees, speed=-15)


class Edge:
    @brick_method
    def at_edge(self, level=60):
        return self.reflection() >= level


class BothEdges:
    @brick_method
    def at_edge(self, level=60):
        return self.reflection(1) >= level or self.reflection(3) >= level


class Ring:
    @brick_method
    def at_edge(self, level=60):
        return self.reflection(1) >= level or self.reflection(4) >= level


class Aim:
    @brick_method
    def face_nearer(self, margin=50):
        left = self.distance_mm(2)
        right = self.distance_mm(4)
        if min(left, right) >= 150 and max(left, right) < 2550:
            if left + margin < right:
                self.face_left()
            elif right + margin < left:
                self.face_right()


class Mixer:
    @brick_method
    def mix(self, thrust=20, pitch=0, roll=0):
        front = thrust - pitch
        rear = thrust + pitch
        left = thrust - roll
        right = thrust + roll
        self.log(front, rear, left, right)


class Spin:
    @brick_method
    def spin_on_beacon(self):
        if self.remote() == 9:
            self.twirl()


class BalanceBeam:
    @command
    def tilt(self, degrees=15):
        """One leg pushes down and comes back up. Positive uses the rider on B, negative the one on C."""
        rock(self, "B" if degrees > 0 else "C", travel(degrees, 20))


class Barrow:
    @brick_method
    def carry_step(self):
        key = self.remote()
        if key == 5:
            self.step()
        elif key == 9:
            self.steer_barrow()


class Crank:
    @brick_method
    def crank_steps(self, count=2):
        for _ in range(count):
            self.advance_crank()


class Rabbit:
    @brick_method
    def hop(self):
        self.twitch()
        self.flex()


class Racer:
    @command
    def bend(self, degrees=10, travel_degrees=45):
        self.steer(degrees)
        _axis_pair(self, travel_degrees, 180)
        self.steer(-degrees)


def _axis_pair(robot, degrees, limit):
    robot._drive_wheels(degrees=travel(degrees, limit), speed=15 if degrees > 0 else -15)


class Dozer(Tracks):
    @command
    def blade(self, degrees=20):
        _axis(self, "A", degrees, 25)


class Loader(Tracks):
    @command
    def forks(self, degrees=20):
        _axis(self, "A", degrees, 40)


class Dino:
    @brick_method
    def bite(self):
        if self.pressed():
            self.open_jaw()
            self.wait(0.2)
            self.close_jaw()


class Droid(Tracks):
    @brick_method
    def scan_on_contact(self):
        if self.pressed():
            self.scan()


class Dog(Tracks):
    @brick_method
    def wag_on_color(self, shade=5):
        if self.color() == shade:
            self.wag()


class Feeder:
    @brick_method
    def feed_until_mark(self, count=5, below=35):
        for _ in range(count):
            if self.on_line(below):
                break
            self.feed()


class Plotter:
    @command
    def pen(self, degrees=180):
        # Start with the grey rod at its lowest. By calculation it meets the carriage at about
        # 85 degrees. Half a turn lifts the pen, the next half turn either way lowers it.
        _axis(self, "B", degrees, 180)

    @command
    def move_x(self, degrees=20):
        _axis(self, "A", degrees, 25)

    @command
    def move_y(self, degrees=20):
        _axis(self, "C", degrees, 30)


class Targets:
    @brick_method
    def try_paddle(self, number=2):
        if not self.pressed() and self.proximity() > 25:
            self.paddle(number)


class Shells:
    @brick_method
    def shuffle(self, rounds=1):
        for _ in range(rounds):
            self.swap_left()
            self.swap_right()


class Guitar:
    @brick_method
    def fret(self):
        return min(11, self.proximity() * 12 // 100)


class Stickers:
    @brick_method
    def scan_sticker(self, index):
        n = index
        red, green, blue = self.rgb()
        self.log(n, red, green, blue)


class Explorer(Tracks, Bumper):
    @brick_method
    def path_clear(self, threshold=30):
        return not self.pressed() and self.proximity() > threshold


class Route:
    @command
    def out_and_back(self, degrees=90):
        amount = travel(degrees, 720)
        self.move(degrees=amount, speed=15 if degrees > 0 else -15)
        self.move(degrees=amount, speed=-15 if degrees > 0 else 15)


class Fork:
    @brick_method
    def use_tool_on_enter(self, degrees=30):
        if self.button(2):
            self.tool(degrees)


class Competition(Route):
    @command
    def corner(self, degrees=90, angle=90):
        self.move(degrees=travel(degrees, 720), speed=15 if degrees > 0 else -15)
        self.drive_turn(angle, speed=15)


class Plate:
    @command
    def move_x(self, degrees=10):
        _axis(self, "A", degrees, 15)

    @command
    def move_y(self, degrees=10):
        _axis(self, "D", degrees, 15)


class Stripe:
    @brick_method
    def across_stripe(self, below=35):
        return self.reflection(1) < below and self.reflection(3) < below and self.reflection(4) < below


class Light:
    @brick_method
    def line_error(self, target=45):
        return target - self.reflection()


class Yaw:
    @brick_method
    def drifted(self, degrees=10):
        return abs(self.heading()) > degrees


class RangeArray:
    @brick_method
    def path_clear(self, mm=200):
        left = self.distance_mm(1)
        right = self.distance_mm(2)
        front = self.distance_mm(4)
        return min(left, min(right, front)) > mm and max(left, max(right, front)) < 2550


class Rack:
    @command
    def rack(self, degrees=15):
        _axis(self, "A", degrees, 20)


class Steering:
    @command
    def steer(self, degrees=10):
        _axis(self, "A", degrees, 10)

    @command
    def advance(self, degrees=45):
        _axis(self, "B", degrees, 180)

    @command
    def bend(self, degrees=10, travel_degrees=45):
        self.steer(degrees)
        self.advance(travel_degrees)
        self.steer(-degrees)


class Walker:
    @command
    def stride(self, degrees=25):
        _axis_pair(self, degrees, 45)
        _axis_pair(self, -degrees, 45)


class Linkage:
    @command
    def shift(self, degrees=10):
        _axis(self, "A", degrees, 15)


class Hoist:
    @command
    def hoist(self, degrees=15):
        _axis(self, "A", degrees, 45)


class Trigger:
    @brick_method
    def signal_on_touch(self):
        if self.pressed():
            self.led("orange")
        else:
            self.led("green")


class Goal:
    @brick_method
    def score_side(self):
        return self.pressed(2) - self.pressed(1)


class Carousel:
    @brick_method
    def index_if_loaded(self):
        if self.color() != 0:
            self.motor("A", degrees=30, speed=15)


class Candidate:
    @brick_method
    def has_piece(self, mm=150):
        return self.distance_mm() <= mm and self.color() != 0


class Card:
    @brick_method
    def read_card(self):
        shade = 0
        if self.pressed():
            shade = self.color()
        return shade


class Motion:
    @brick_method
    def vibrating(self, threshold=10):
        return abs(self.gyro_rate()) > threshold


class Clock:
    @command
    def tick(self):
        self.motor("B", degrees=12, speed=15)
        self.motor("C", degrees=24, speed=15)


class Chase:
    @command
    def chase_step(self):
        self.motor("C", degrees=60, speed=15)
        self.wait(0.2)
        self.motor("B", degrees=45, speed=15)


class Scanner:
    @brick_method
    def scan_strip(self, count=5):
        for _ in range(count):
            shade = self.color()
            self.log(shade)
            if shade == 0:
                break
            self.motor("B", degrees=20, speed=15)


class Remember:
    @brick_method
    def matches(self, target):
        return self.pressed() and target != 0 and self.color() == target


class Lock:
    @brick_method
    def unlocked(self):
        accepted = 0
        if self.button(5):
            self.wait(0.2)
            accepted = self.button(4)
        return accepted


class Measure:
    @brick_method
    def count_marks(self, samples=8):
        count = 0
        held = 0
        for _ in range(samples):
            if self.button(2):
                if not held:
                    count += 1
                held = 1
            else:
                held = 0
            self.wait(0.1)
        return count


class Panel:
    @brick_method
    def ready(self):
        return self.button(2)


class Nearest:
    @brick_method
    def nearest_mm(self, samples=5):
        nearest = 2550
        for _ in range(samples):
            nearest = min(nearest, self.distance_mm())
            self.wait(0.1)
        return nearest


class Gesture:
    @brick_method
    def direction(self):
        return self.button(4) - self.button(5)


# Catalog lesson keys deliberately select behavior by mechanism, independent of kit.
_GROUPS = {
    Load: "driving-base", Sort: "color-sorter", Balance: "gyro-boy", Pet: "puppy", Arm: "robot-arm",
    Tracks: "tracker hammer spinner claw ball", Grab: "gripper", Storm: "storm",
    Snake: "snake", Scorpion: "scorpion", Explorer: "explore explorer-remote", Stickers: "cube white",
    Fork: "enterprise enterprise-range enterprise-dual discovery discovery-range discovery-dual "
          "droidbot-2 droidbot-jr homi3 endeavour driving-bas3",
    Carrier: "cor3 compact-bot fll-track-tool",
    Bumper: "cyberbot domabot", Escape: "nxt-rov3r nxtbot",
    Route: "nxt-driving-base nxt-camp-bot fll-drive fll-tracks fll-reverse",
    BothEdges: "triple-torque", Ring: "simple-sugo", Aim: "sambot",
    Edge: "four-wheel-sumo flipper-sumo fll-ring", Mixer: "quadcopter", Spin: "wytch3",
    BalanceBeam: "seesaw", Barrow: "porter", Crank: "im-possible-too roost3r", Rabbit: "east3r-bunny",
    Racer: "rac3r", Dozer: "robodoz3r", Loader: "bobb3e", Dino: "dinosaur", Droid: "droid",
    Light: "ev3meg fll-line fll-dual fll-light", Dog: "kraz3", Feeder: "mr-b3am",
    Plotter: "plott3r", Targets: "wack3m", Shells: "sh3ll-game", Guitar: "guitar",
    Competition: "fll-competition", Plate: "fll-xy", Stripe: "fll-triple fll-three-light",
    Yaw: "fll-align fll-gyro fll-light-gyro fll-angle", Front: "fll-relay fll-turtle fll-range",
    RangeArray: "fll-three-range", Rack: "fll-rack",
    Steering: "fll-car fll-small-car fll-diff fll-bike fll-small-bike", Walker: "fll-gait",
    Linkage: "fll-link", Hoist: "fll-crane", Trigger: "fll-touch", Goal: "fll-goal",
    Nearest: "fll-signal fll-range-log", Carousel: "fll-color-wheel", Candidate: "fll-sort",
    Card: "fll-atm", Motion: "fll-rate balance-drive balance-remote", Clock: "fll-clock", Chase: "fll-chase",
    Scanner: "fll-barcode", Remember: "fll-memory", Lock: "fll-lock", Measure: "fll-measure",
    Panel: "fll-panel", Gesture: "fll-gesture",
}
_BEHAVIORS = {name: cls for cls, names in _GROUPS.items() for name in names.split()}


def behavior_for(lesson):
    return _BEHAVIORS.get(lesson)
