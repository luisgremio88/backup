// Copyright Epic Games, Inc. All Rights Reserved.

#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "DW3GameFlowController.generated.h"

class UUserWidget;

UCLASS()
class DW3REMAKE_API ADW3GameFlowController : public AActor
{
	GENERATED_BODY()

public:
	ADW3GameFlowController();

protected:
	virtual void BeginPlay() override;

	UPROPERTY(EditDefaultsOnly, Category = "DW3|GameFlow")
	TSubclassOf<UUserWidget> IntroWidgetClass;

	UPROPERTY(Transient)
	TObjectPtr<UUserWidget> ActiveIntroWidget;

private:
	void FinishIntro();
};
