from setuptools import setup

package_name = 'crop_sensor_pkg'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='archanna',
    maintainer_email='archanna@todo.todo',
    description='Crop Monitoring Sensor Package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'camera_node = crop_sensor_pkg.camera_node:main',
            'lidar_node = crop_sensor_pkg.lidar_node:main',
            'row_navigator = crop_sensor_pkg.row_navigator:main',
        ],
    },
)