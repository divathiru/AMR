from setuptools import find_packages, setup
import os
from glob import glob
package_name = 'amr_bringup'
setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py') + glob('launch/*.launch.py')),
                (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
                                (os.path.join('share', package_name, 'config'), glob('config/*')),
                                (os.path.join('share', package_name, 'maps'), glob('maps/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='robot',
    maintainer_email='robot@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            "pub = amr_bringup.pub:main",
            "run = amr_bringup.run:main",
            "tick = amr_bringup.ticks:main",
            "control = amr_bringup.control:main",
            "diff = amr_bringup.diff:main",
            "imucontrol = amr_bringup.imucontrol:main",
            "pose1 = amr_bringup.pose:main",
            "stop = amr_bringup.stop:main",
            "imu = amr_bringup.imu:main",
            "pose2 = amr_bringup.pose2:main"
        ],
    },
)
