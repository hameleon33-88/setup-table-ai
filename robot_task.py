class SetupTableTask:
    def __init__(self, robot):
        self.robot = robot

    def run(self):
        self.navigate_to_workspace()
        self.identify_components()
        self.position_tabletop()
        self.attach_legs()
        self.check_stability()
        self.flip_table()
        self.final_check()

    def navigate_to_workspace(self):
        self.robot.move_to("assembly_area")

    def identify_components(self):
        required_parts = ["tabletop", "leg_1", "leg_2", "leg_3", "leg_4", "screws"]
        for part in required_parts:
            self.robot.detect_object(part)

    def position_tabletop(self):
        self.robot.pick("tabletop")
        self.robot.place("tabletop", orientation="upside_down")

    def attach_legs(self):
        for leg in ["leg_1", "leg_2", "leg_3", "leg_4"]:
            self.robot.align(leg, "tabletop")
            self.robot.fastening_tool.attach(leg, target="tabletop")

    def check_stability(self):
        assert self.robot.sensor.check_stability(), "Table is unstable"

    def flip_table(self):
        self.robot.rotate_object("tabletop", angle=180)

    def final_check(self):
        self.robot.sensor.verify_level()
        self.robot.confirm_task_complete("Setup the table")
