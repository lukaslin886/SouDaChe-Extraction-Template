# SouDaChe-Extraction-Template (搜打徹撤離模板) - Unreal Engine 5 遷移指南

這份指南將協助你將目前的 Python (Ursina) 原型重建為 Unreal Engine 5 的高品質遊戲。

## 1. 專案設置 (Project Setup)
*   **引擎版本**: 建議使用 Unreal Engine 5.3 或 5.4。
*   **模板 (Template)**: 選擇 **First Person (第一人稱)** 模板，選擇 C++ 或 Blueprint 專案皆可。
*   **目標平台**: Desktop / Console。
*   **品質預設**: Maximum / Raytracing (如果你想要「奢華」畫質)。

## 2. 核心機制重建 (Core Mechanics)

### A. 玩家角色 (Player Character)
在 `BP_FirstPersonCharacter` (或新建的 C++ Character) 中新增變數：
*   `Health` (Float, Default: 100)
*   `Ammo` (Integer, Default: 30)
*   `Inventory` (Array of Strings/Names)
*   `HasGoldDuck` (Boolean)

### B. 射擊系統 (Shooting)
UE5 的第一人稱模板已經有發射投射物 (Projectile) 的機制。
*   **改為射線檢測 (Hitscan)**: 為了像《逃離塔科夫》那樣精準，建議改用 `LineTraceByChannel`。
*   **邏輯**:
    1.  當按下左鍵 -> 檢查 `Ammo > 0`。
    2.  `Ammo = Ammo - 1`。
    3.  播放槍聲 (Play Sound 2D) 和 槍口特效 (Spawn Emitter at Location)。
    4.  執行 `LineTraceByChannel` (從攝影機向前)。
    5.  如果 `Hit Actor` 是敵人 -> 呼叫敵人的 `ApplyDamage` 事件。

### C. 敵人 AI (Enemy AI)
不要用簡單的 `Update()` 追蹤，改用 UE5 強大的 **Behavior Tree (行為樹)**。
1.  **Blackboard**: 建立變數 `TargetActor` (Object)。
2.  **AI Controller**: 使用 `AIPerception` 來「看見」玩家。
3.  **Behavior Tree**:
    *   **Selector**:
        *   **Sequence (Attack)**: 如果看見玩家 -> `MoveTo` 玩家 -> 播放攻擊動畫 -> `ApplyDamage` 給玩家。
        *   **Sequence (Patrol)**: 隨機在導航網格 (NavMesh) 上找一點移動。

### D. 戰利品 (Loot)
建立一個 `BP_LootBase` (Actor)：
1.  新增 `StaticMesh` (外觀)。
2.  新增 `SphereCollision` (撿拾範圍)。
3.  **OnComponentBeginOverlap**:
    *   檢查重疊的是否為玩家。
    *   如果是 -> 執行撿拾邏輯 (加彈藥/補血/放入背包)。
    *   `DestroyActor`。

### E. 撤離點 (Extraction Zone)
建立一個 `BP_ExtractionZone` (Actor)：
1.  新增 `BoxCollision` (撤離範圍)。
2.  **OnComponentBeginOverlap**:
    *   檢查玩家背包是否有 "Gold Duck"。
    *   如果有 -> 顯示 "Extraction Successful" -> 結束遊戲或載入下一關。

## 3. 美術資產 (Assets)
這是 UE5 的強項，你可以使用 **Quixel Bridge** (內建於 UE5) 免費取得數千種高畫質資產：
*   **地面**: 使用 Quixel 的 "Mossy Ground" 或 "Concrete"。
*   **牆壁**: 使用 Quixel 的 "Brick Wall" 或 "Plaster"。
*   **道具**: 搜尋 "Crate", "Barrel", "Medical" 等。
*   **鴨子**: 你可能需要自己匯入鴨子模型 (FBX)，或者用 Quixel 的某個鳥類模型暫代。

## 4. 程式碼參考
請參考 `UE5_Migration/DuckovCharacter.cpp` 查看 C++ 邏輯的寫法。
