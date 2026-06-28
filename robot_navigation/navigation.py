import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotNavigation(Node):
    def __init__(self):
        super().__init__('navigation')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.get_logger().info('Navigation Node has been started.')

    def timer_callback(self):
        msg = Twist()
        # Move forward and turn slightly
        msg.linear.x = 0.5
        msg.angular.z = 0.2
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: linear="%s", angular="%s"' % (msg.linear.x, msg.angular.z))

def main(args=None):
    rclpy.init(args=args)
    navigation = RobotNavigation()
    try:
        rclpy.spin(navigation)
    except KeyboardInterrupt:
        pass
    finally:
        navigation.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
