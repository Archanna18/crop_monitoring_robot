import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped

class RowNavigator(Node):
    def __init__(self):
        super().__init__('row_navigator')
        self.action_client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
        
        # Your exact field coordinates!
        row_spacing = 0.5  # distance between rows
        left_x = -2.14
        right_x = 2.18
        top_y = 1.73
        bottom_y = -1.48

        # Generate rows automatically
        self.waypoints = []
        y = bottom_y
        going_right = True
        while y <= top_y:
            if going_right:
                self.waypoints.append((left_x, y))
                self.waypoints.append((right_x, y))
            else:
                self.waypoints.append((right_x, y))
                self.waypoints.append((left_x, y))
            y += row_spacing
            going_right = not going_right

        self.current_waypoint = 0
        self.get_logger().info(f'Row Navigator Started! Total waypoints: {len(self.waypoints)}')

        # Wait for Nav2
        self.get_logger().info('Waiting for Nav2...')
        self.action_client.wait_for_server()
        self.get_logger().info('Nav2 Ready! Starting row navigation...')
        self.navigate_to_next_waypoint()

    def navigate_to_next_waypoint(self):
        if self.current_waypoint >= len(self.waypoints):
            self.get_logger().info('✅ Field coverage complete!')
            return

        x, y = self.waypoints[self.current_waypoint]
        self.get_logger().info(f'Going to waypoint {self.current_waypoint + 1}/{len(self.waypoints)}: x={x}, y={y}')

        goal_msg = NavigateToPose.Goal()
        goal_msg.pose = PoseStamped()
        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.pose.position.x = x
        goal_msg.pose.pose.position.y = y
        goal_msg.pose.pose.orientation.w = 1.0

        self.action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback
        ).add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected!')
            return
        goal_handle.get_result_async().add_done_callback(self.result_callback)

    def result_callback(self, future):
        self.get_logger().info(f'✅ Reached waypoint {self.current_waypoint + 1}!')
        self.current_waypoint += 1
        self.navigate_to_next_waypoint()

    def feedback_callback(self, feedback):
        self.get_logger().info('Navigating...')

def main(args=None):
    rclpy.init(args=args)
    navigator = RowNavigator()
    rclpy.spin(navigator)
    rclpy.shutdown()

if __name__ == '__main__':
    main()