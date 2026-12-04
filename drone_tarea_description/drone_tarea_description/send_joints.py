#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray
import math
import time


class SendJoints(Node):

    def __init__(self):
        super().__init__('send_joints')

        self.publisher = self.create_publisher(
            Float64MultiArray,
            '/propeller_position_controller/commands',
            10
        )

    def esperar_controlador(self):
        self.get_logger().info('Esperando conexión con el controlador...')

        while rclpy.ok() and self.publisher.get_subscription_count() == 0:
            self.get_logger().info('Aún no hay suscriptor. Verifica que Gazebo esté abierto y el controlador activo.')
            rclpy.spin_once(self, timeout_sec=0.5)

        self.get_logger().info('Controlador conectado.')

    def enviar_angulo(self, angulo_rad):
        msg = Float64MultiArray()

        msg.data = [
            angulo_rad,
            angulo_rad,
            angulo_rad,
            angulo_rad
        ]

        self.publisher.publish(msg)

    def mover_de_0_a_360(self):
        self.get_logger().info('Moviendo hélices suavemente de 0° a 360°...')

        paso_grados = 1       # avance: 1 grado por paso
        frecuencia = 30       # publicaciones por segundo
        dt = 1.0 / frecuencia

        for angulo_grados in range(0, 361, paso_grados):
            angulo_rad = math.radians(angulo_grados)

            self.enviar_angulo(angulo_rad)

            if angulo_grados % 30 == 0:
                self.get_logger().info(
                    f'Ángulo: {angulo_grados}° = {angulo_rad:.3f} rad'
                )

            rclpy.spin_once(self, timeout_sec=0.001)
            time.sleep(dt)

        self.get_logger().info('Movimiento completado: 360° alcanzados.')

        # Mantiene la última posición unos segundos para que se vea en Gazebo
        for _ in range(30):
            self.enviar_angulo(2 * math.pi)
            rclpy.spin_once(self, timeout_sec=0.001)
            time.sleep(dt)


def main(args=None):
    rclpy.init(args=args)

    node = SendJoints()
    node.esperar_controlador()
    node.mover_de_0_a_360()

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
