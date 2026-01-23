from setuptools import setup
import os
from glob import glob

package_name = 'amr_navigation'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Include launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        # Include configuration files
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
        (os.path.join('share', package_name, 'config'), glob('config/*.pgm')),
                (os.path.join('share', package_name, 'params'), glob('params/*.yaml')),
                (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Your Name',
    maintainer_email='your_email@example.com',
    description='Navigation package for AMR robot',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'yaml_waypoint_follower = amr_navigation.yaml_waypoint_follower:main',
            'waypoint_follower = amr_navigation.waypoint_follower:main',
            'publish_place = amr_navigation.publish_place:main',
            'waypoint_follower2 = amr_navigation.waypoint_follower2:main',

        ],
    },
)
