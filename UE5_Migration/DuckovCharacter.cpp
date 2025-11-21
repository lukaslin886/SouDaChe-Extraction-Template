// DuckovCharacter.cpp
#include "DuckovCharacter.h"
#include "Kismet/GameplayStatics.h"
#include "DrawDebugHelpers.h"

ADuckovCharacter::ADuckovCharacter()
{
	PrimaryActorTick.bCanEverTick = true;
    Health = 100.0f;
    Ammo = 30;
    FireRate = 0.15f; // 連發速度
    LastFireTime = 0.0f;
}

void ADuckovCharacter::BeginPlay()
{
	Super::BeginPlay();
}

void ADuckovCharacter::Tick(float DeltaTime)
{
	Super::Tick(DeltaTime);
}

void ADuckovCharacter::SetupPlayerInputComponent(UInputComponent* PlayerInputComponent)
{
	Super::SetupPlayerInputComponent(PlayerInputComponent);
    // 綁定射擊按鍵 (需要在 Project Settings -> Input 中設定 "Fire")
    PlayerInputComponent->BindAction("Fire", IE_Pressed, this, &ADuckovCharacter::Fire);
}

void ADuckovCharacter::Fire()
{
    // 檢查彈藥與冷卻
    float CurrentTime = GetWorld()->GetTimeSeconds();
    if (Ammo <= 0 || CurrentTime - LastFireTime < FireRate)
    {
        return;
    }

    Ammo--;
    LastFireTime = CurrentTime;

    // 執行射線檢測 (Raycast)
    FHitResult Hit;
    FVector Start = GetFirstPersonCameraComponent()->GetComponentLocation();
    FVector ForwardVector = GetFirstPersonCameraComponent()->GetForwardVector();
    FVector End = Start + (ForwardVector * 5000.0f); // 50公尺射程

    FCollisionQueryParams TraceParams;
    TraceParams.AddIgnoredActor(this);

    bool bHit = GetWorld()->LineTraceSingleByChannel(Hit, Start, End, ECC_Visibility, TraceParams);

    if (bHit)
    {
        // 畫出除錯線 (Debug Line)
        DrawDebugLine(GetWorld(), Start, End, FColor::Red, false, 1.0f);

        // 造成傷害
        AActor* HitActor = Hit.GetActor();
        if (HitActor)
        {
            UGameplayStatics::ApplyDamage(HitActor, 10.0f, GetController(), this, UDamageType::StaticClass());
        }
    }
}

float ADuckovCharacter::TakeDamage(float DamageAmount, struct FDamageEvent const& DamageEvent, class AController* EventInstigator, AActor* DamageCauser)
{
    Health -= DamageAmount;
    if (Health <= 0)
    {
        // 死亡邏輯
        UE_LOG(LogTemp, Warning, TEXT("Player Died!"));
    }
    return DamageAmount;
}
