points = 0
class PointsForPlace:
    points = 0

    @staticmethod
    def get_points_for_place(place):
        if place > 100:
            print('Баллы начисляются только первым 100 участникам')
            return points
        elif place < 1:
            print('Спортсмен не может занять нулевое или отрицательное место')
            return points
        else:
            return 101 - place
            
             


class PointsForMeters:
    points = 0

    @staticmethod
    def get_points_for_meters(meters):
        if meters < 0:
            print('Количество метров не может быть отрицательным')
            return points
        else:
            return meters * 0.5

class TotalPoints(PointsForPlace, PointsForMeters):

    
    def get_total_points(self, place, meters):
        self.place = super().get_points_for_place(place)
        self.meters = super().get_points_for_meters(meters)
        return self.place + self.meters


points_for_place = PointsForPlace()
print(points_for_place.get_points_for_place(10))

points_for_meters = PointsForMeters()
print(points_for_meters.get_points_for_meters(10))

total_points = TotalPoints()
print(total_points.get_points_for_place(10))
print(total_points.get_points_for_meters(10))
print(total_points.get_total_points(100, 10))