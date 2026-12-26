# 项目说明与第三方依赖

WatchLink 与 CASIO 无隶属或授权关系。品牌与型号仅用于说明兼容性。仓库不包含手表系统固件、厂商应用或个人抓包记录。

## 技术参考

- [CASIO 3578 操作指南](https://support.casio.com/global/cn/wat/manual/3578_cn-zh/NHCXSYmcmqrmhc.html)
- [gsync](https://github.com/krax1337/gsync) 的时间同步流程为时钟数据交换提供参考。C++ 实现位于 BX5600_NTP 目录。

## 依赖

- [PlatformIO Espressif 32](https://github.com/platformio/platform-espressif32) 6.10.0
- [Arduino-ESP32](https://github.com/espressif/arduino-esp32) 与其 ESP-IDF 组件
- [NimBLE-Arduino](https://github.com/h2zero/NimBLE-Arduino) 1.4.3
- [pySerial](https://github.com/pyserial/pyserial) 3.5 和 [esptool](https://github.com/espressif/esptool) 4.8.1

项目自身尚未指定开源许可证。第三方组件遵循各自许可证。发布或再分发二进制文件前请核对对应版本的署名、许可文本和源码提供要求。
