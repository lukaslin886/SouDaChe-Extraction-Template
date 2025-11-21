// DuckovCharacter.h
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "DuckovCharacter.generated.h"

UCLASS()
class ESCAPEFROMDUCKOV_API ADuckovCharacter : public ACharacter
{
	GENERATED_BODY()

public:
	ADuckovCharacter();

protected:
	virtual void BeginPlay() override;

public:	
	virtual void Tick(float DeltaTime) override;
	virtual void SetupPlayerInputComponent(class UInputComponent* PlayerInputComponent) override;

    // 玩家屬性
    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Attributes")
    float Health;

    UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Attributes")
    int32 Ammo;

    UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Inventory")
    TArray<FString> Inventory;

    // 射擊功能
    UFUNCTION(BlueprintCallable, Category = "Combat")
    void Fire();

    // 受到傷害
    virtual float TakeDamage(float DamageAmount, struct FDamageEvent const& DamageEvent, class AController* EventInstigator, AActor* DamageCauser) override;

private:
    // 射擊冷卻
    float LastFireTime;
    float FireRate;
};
