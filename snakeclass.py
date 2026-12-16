from turtle import Turtle


class Slithersnake:
    def __init__(self):
        self.segment_parts = []
        self.starting_pos = [(0, 0), (-20, 0), (-40, 0)]

        self.create_segment()

    def create_segment(self):
        for _ in range(3):
            segment = Turtle()
            segment.shape("square")
            segment.color("green")
            segment.speed("fastest")
            segment.shapesize(stretch_wid=1, stretch_len=1)
            segment.penup()
            self.segment_parts.append(segment)

        for segment, coord in zip(self.segment_parts, self.starting_pos):
            segment.goto(coord)

    def move_snake(self):
        aux_tail = self.segment_parts[-1].position()

        for index in range(len(self.segment_parts) - 1, 0, -1):
            new_x = self.segment_parts[index - 1].xcor()
            new_y = self.segment_parts[index - 1].ycor()

            self.segment_parts[index].goto(new_x, new_y)

        self.segment_parts[0].forward(20)

        return aux_tail

    def glid_up(self):
        self.segment_parts[0].setheading(90)

    def glid_down(self):
        self.segment_parts[0].setheading(270)

    def glif_west(self):
        self.segment_parts[0].setheading(180)

    def glif_east(self):
        self.segment_parts[0].setheading(0)

    def extend_snake(self, aux_tail):
        new_seg = Turtle()
        new_seg.shape("square")
        new_seg.color("green")
        new_seg.penup()
        new_seg.goto(aux_tail)

        self.segment_parts.append(new_seg)
    def reset(self):
        for segment in self.segment_parts:
            segment.hideturtle()

        self.segment_parts.clear()
        self.create_segment()
        self.segment_parts[0].setheading(0)

  
       
        