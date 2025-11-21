# SouDaChe-Extraction-Template (搜打徹撤離模板)

這是一個基於 Python (Ursina Engine) 與 Unreal Engine 5 的「搜打徹」(Loot, Fight, Extract) 遊戲開發模板。
靈感來自《逃離塔科夫》(Escape from Tarkov)，旨在提供一個最簡可行產品 (MVP) 框架，讓開發者能快速構建撤離類射擊遊戲。

## 專案結構

本倉庫包含三個主要部分：

1.  **EscapeFromDuckov (2D Prototype)**
    *   使用 Python + Pygame 開發的 2D 原型。
    *   包含基本的移動、射擊、搜刮與撤離邏輯。

2.  **EscapeFromDuckov3D (3D Playable Demo)**
    *   使用 Python + Ursina Engine 開發的 3D 可玩版本。
    *   **特色**：
        *   第一人稱射擊 (FPS) 控制。
        *   敵人 AI (追蹤與攻擊)。
        *   戰利品系統 (彈藥、補血、黃金鴨)。
        *   撤離機制。
        *   穩定的物理與碰撞處理 (已修復常見崩潰問題)。

3.  **UE5_Migration (Unreal Engine 5 遷移指南)**
    *   協助將專案升級至 3A 級引擎的完整指南。
    *   包含 C++ 角色類別 (`DuckovCharacter`) 範本。
    *   詳細的藍圖與資產設置說明。

## 快速開始 (3D 版本)

### 安裝依賴
```bash
pip install ursina
```

### 執行遊戲
```bash
python EscapeFromDuckov3D/main.py
```

## 操作說明
*   **WASD**: 移動
*   **滑鼠**: 視角控制
*   **左鍵 (按住)**: 射擊
*   **ESC**: 退出遊戲

## 授權
MIT License
