class Point:
    'class that represents a point in the plane'

    def __init__(self, xcoord=0, ycoord=0):
        ''' (Point,number, number) -> None
        initialize point coordinates to (xcoord, ycoord)'''
        self.x = xcoord
        self.y = ycoord

    def setx(self, xcoord):
        ''' (Point,number)->None
        Sets x coordinate of point to xcoord'''
        self.x = xcoord

    def sety(self, ycoord):
        ''' (Point,number)->None
        Sets y coordinate of point to ycoord'''
        self.y = ycoord

    def get(self):
        '''(Point)->tuple
        Returns a tuple with x and y coordinates of the point'''
        return (self.x, self.y)

    def move(self, dx, dy):
        '''(Point,number,number)->None
        changes the x and y coordinates by dx and dy'''
        self.x += dx
        self.y += dy

    def __eq__(self, other):
        '''(Point,Point)->bool
        Returns True if self and other have the same coordinates'''
        return self.x == other.x and self.y == other.y
    def __repr__(self):
        '''(Point)->str
        Returns canonical string representation Point(x, y)'''
        return 'Point('+str(self.x)+','+str(self.y)+')'
    def __str__(self):
        '''(Point)->str
        Returns nice string representation Point(x, y).
        In this case we chose the same representation as in __repr__'''
        return 'Point('+str(self.x)+','+str(self.y)+')'



########################################
# Rectangle class
########################################

class Rectangle:
    'Class that represents a rectangle in the plane'

    def __init__(self, bottom_left, top_right, color):
        '''(Rectangle,Point,Point,str)->None
        Initializes a rectangle with two corners and a color.
        Precondition: bottom_left coordinates are less than
        or equal to top_right coordinates.
        '''
        self.bottom_left = bottom_left
        self.top_right = top_right
        self.color = color

    def __repr__(self):
        '''(Rectangle)->str
        Returns the canonical string representation of the rectangle.
        '''
        return 'Rectangle(' + repr(self.bottom_left) + ',' + repr(self.top_right) + ',' + repr(self.color) + ')'

    def __str__(self):
        '''(Rectangle)->str
        Returns a readable string representation of the rectangle.
        '''
        return ("I am a " + self.color +
            " rectangle with bottom left corner at " +
            str(self.bottom_left.get()) +
            " and top right corner at " +
            str(self.top_right.get()) + ".")

    def __eq__(self, other):
        '''(Rectangle,Rectangle)->bool
        Returns True if both rectangles have the same corners
        and color.
        '''
        return (self.bottom_left == other.bottom_left
                and self.top_right == other.top_right
                and self.color == other.color)

    def get_bottom_left(self):
        '''(Rectangle)->Point
        Returns the bottom-left corner.
        '''
        return self.bottom_left

    def get_top_right(self):
        '''(Rectangle)->Point
        Returns the top-right corner.
        '''
        return self.top_right

    def get_color(self):
        '''(Rectangle)->str
        Returns the color of the rectangle.
        '''
        return self.color

    def reset_color(self, color):
        '''(Rectangle,str)->None
        Changes the color of the rectangle.
        '''
        self.color = color

    def get_perimeter(self):
        '''(Rectangle)->number
        Returns the perimeter of the rectangle.
        '''
        width = self.top_right.x - self.bottom_left.x
        height = self.top_right.y - self.bottom_left.y

        return 2 * (width + height)

    def get_area(self):
        '''(Rectangle)->number
        Returns the area of the rectangle.
        '''
        width = self.top_right.x - self.bottom_left.x
        height = self.top_right.y - self.bottom_left.y

        return width * height

    def move(self, dx, dy):
        '''(Rectangle,number,number)->None
        Moves the rectangle by dx and dy.
        '''
        self.bottom_left.move(dx, dy)
        if self.top_right is not self.bottom_left:
            self.top_right.move(dx, dy)

    def intersects(self, other):
        '''(Rectangle,Rectangle)->bool
        Returns True if the two rectangles have at least
        one point in common.
        '''
        if self.top_right.x < other.bottom_left.x:
            return False

        elif self.bottom_left.x > other.top_right.x:
            return False

        elif self.top_right.y < other.bottom_left.y:
            return False

        elif self.bottom_left.y > other.top_right.y:
            return False

        else:
            return True

    def contains(self, x, y):
        '''(Rectangle,number,number)->bool
        Returns True if the point is inside or on the
        boundary of the rectangle.
        '''
        return (self.bottom_left.x <= x <= self.top_right.x
                and self.bottom_left.y <= y <= self.top_right.y)



########################################
# Canvas class
########################################

class Canvas:
    'Class that represents a collection of rectangles'

    def __init__(self):
        '''(Canvas)->None
        Initializes an empty canvas.
        '''
        self.rectangles = []

    def __repr__(self):
        '''(Canvas)->str
        Returns the canonical string representation of the canvas.
        '''
        return 'Canvas(' + repr(self.rectangles) + ')'
    
    def __len__(self):
        '''(Canvas)->int
        Returns the number of rectangles in the canvas.
        '''
        return len(self.rectangles)

    def add_one_rectangle(self, rectangle):
        '''(Canvas,Rectangle)->None
        Adds a rectangle to the canvas.
        '''
        self.rectangles.append(rectangle)

    def count_same_color(self, color):
        '''(Canvas,str)->int
        Returns the number of rectangles of the given color.
        '''
        count = 0

        for rectangle in self.rectangles:
            if rectangle.get_color() == color:
                count += 1

        return count

    def total_perimeter(self):
        '''(Canvas)->number
        Returns the sum of the perimeters of all rectangles.
        '''
        total = 0

        for rectangle in self.rectangles:
            total += rectangle.get_perimeter()

        return total

    def min_enclosing_rectangle(self):
        '''(Canvas)->Rectangle
        Returns the smallest rectangle containing all
        rectangles in the canvas.
        Precondition: the canvas contains at least one rectangle.
        '''
        first = self.rectangles[0]

        min_x = first.get_bottom_left().x
        min_y = first.get_bottom_left().y
        max_x = first.get_top_right().x
        max_y = first.get_top_right().y

        for rectangle in self.rectangles:
            bottom_left = rectangle.get_bottom_left()
            top_right = rectangle.get_top_right()

            min_x = min(min_x, bottom_left.x)
            min_y = min(min_y, bottom_left.y)
            max_x = max(max_x, top_right.x)
            max_y = max(max_y, top_right.y)

        p1 = Point(min_x, min_y)
        p2 = Point(max_x, max_y)

        return Rectangle(p1, p2, 'red')

    def common_point(self):
        '''(Canvas)->bool
        Returns True if all rectangles share a common point.
        '''
        for i in range(len(self.rectangles)):
            for j in range(i + 1, len(self.rectangles)):
                if not self.rectangles[i].intersects(self.rectangles[j]):
                    return False

        return True
