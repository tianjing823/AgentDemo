import unittest
import importlib.util
import sys
import os

# 动态导入包含数字的文件
current_dir = os.path.dirname(os.path.abspath(__file__))
fuc_class_path = os.path.join(current_dir, "2_fuc_class.py")
spec = importlib.util.spec_from_file_location("fuc_class", fuc_class_path)
fuc_class = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fuc_class)
MachineSuperMan = fuc_class.MachineSuperMan
SuperMan = fuc_class.SuperMan

class TestSuperMan(unittest.TestCase):
    
    def setUp(self):
        """测试前的准备工作，创建测试对象"""
        self.robot_xiaoxin = MachineSuperMan("xiaoxin", ["隐身", "穿越", "喷火"], "Robot")
    
    def test_init(self):
        """测试初始化方法"""
        self.assertEqual(self.robot_xiaoxin.name, "xiaoxin")
        self.assertEqual(self.robot_xiaoxin.capability, ["隐身", "穿越", "喷火"])
        self.assertEqual(self.robot_xiaoxin.machine_type, "Robot")
        self.assertEqual(self.robot_xiaoxin.value, 0)
        self.assertIsNotNone(self.robot_xiaoxin.creation_time)
    
    def test_set_value(self):
        """测试设置值的方法"""
        # 测试设置新值
        self.robot_xiaoxin.set_value(100)
        self.assertEqual(self.robot_xiaoxin.value, 100)
        
        # 测试设置负值
        self.robot_xiaoxin.set_value(-50)
        self.assertEqual(self.robot_xiaoxin.value, -50)
        
        # 测试设置零值
        self.robot_xiaoxin.set_value(0)
        self.assertEqual(self.robot_xiaoxin.value, 0)
    
    def test_get_capability(self):
        """测试获取能力的方法"""
        # 测试有效索引
        self.assertEqual(self.robot_xiaoxin.get_capability(0), "隐身")
        self.assertEqual(self.robot_xiaoxin.get_capability(1), "穿越")
        self.assertEqual(self.robot_xiaoxin.get_capability(2), "喷火")
        
        # 测试无效索引（超出范围）
        self.assertIsNone(self.robot_xiaoxin.get_capability(3))
        self.assertIsNone(self.robot_xiaoxin.get_capability(-1))
        self.assertIsNone(self.robot_xiaoxin.get_capability(100))
    
    def test_get_capability_machine_type(self):
        """测试获取机器类型的方法"""
        self.assertEqual(self.robot_xiaoxin.get_capability_machine_type(), "Robot")
        
        # 测试不同类型的机器超人
        android_xiaoxin = MachineSuperMan("xiaoxin", ["飞行", "激光"], "Android")
        self.assertEqual(android_xiaoxin.get_capability_machine_type(), "Android")
    
    def test_inheritance(self):
        """测试继承关系"""
        # 验证是SuperMan的子类
        self.assertTrue(issubclass(MachineSuperMan, SuperMan))
        
        # 验证可以调用父类方法
        self.robot_xiaoxin.set_value(999)
        self.assertEqual(self.robot_xiaoxin.value, 999)
    
    def test_edge_cases(self):
        """测试边界情况"""
        # 测试空能力列表
        empty_robot = MachineSuperMan("empty", [], "Empty")
        self.assertEqual(empty_robot.capability, [])
        self.assertIsNone(empty_robot.get_capability(0))
        
        # 测试空字符串名称
        empty_name_robot = MachineSuperMan("", ["test"], "Test")
        self.assertEqual(empty_name_robot.name, "")
        
        # 测试特殊字符名称
        special_robot = MachineSuperMan("机器人@#$%", ["能力"], "Special")
        self.assertEqual(special_robot.name, "机器人@#$%")

if __name__ == '__main__':
    # 运行测试
    unittest.main(verbosity=2)