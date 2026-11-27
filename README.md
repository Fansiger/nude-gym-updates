# Nude 更新分发

这里只存放 Nude Android 的 `update.json` 与 APK 安装包，不存放源码。

App 内更新清单地址（固定）：

`https://github.com/Fansiger/nude-gym-updates/releases/latest/download/update.json`

每次发版把 `update.json` 和对应 APK 上传到新的 Release，App 会读取最新 Release 里的清单，并按 ABI 下载、校验 SHA-256 与签名后调起安装。

## 发布约定

- `update.json` 里的 `versionCode` 必须大于当前线上版本。
- APK 文件名固定为 `Nude-<version>-<abi>.apk`。
- 清单里的 `sha256` 必须与实际上传的 APK 一致。
- Release tag 使用 `v<version>`，例如 `v1.2.47`。