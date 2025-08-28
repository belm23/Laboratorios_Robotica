import rclpy
from rclpy.node import Node

from std_msgs.msg import Int32

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('subscriber')
        self.subscription = self.create_subscription(Int32,'topic',self.listener_callback,10)
        self.publisher_ = self.create_publisher(Int32, 'topic1', 10)
        self.subscription  

    def mult(self,dato):
        return dato*2 

    def listener_callback(self, msg):
        multipli=self.mult(msg.data)
        msg_env = Int32()
        msg_env.data = multipli
        self.get_logger().info(f'Recibido: {msg.data}, multiplicado: {msg_env.data}')
        self.publisher_.publish(msg_env)

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()
