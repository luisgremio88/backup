// Copyright Epic Games, Inc. All Rights Reserved.

#include "DW3GameFlowController.h"

#include "Blueprint/UserWidget.h"
#include "DW3Remake.h"
#include "Engine/Engine.h"
#include "TimerManager.h"

ADW3GameFlowController::ADW3GameFlowController()
{
	PrimaryActorTick.bCanEverTick = false;
}

void ADW3GameFlowController::BeginPlay()
{
	Super::BeginPlay();

	TSubclassOf<UUserWidget> WidgetClass = IntroWidgetClass;
	if (!WidgetClass)
	{
		WidgetClass = LoadClass<UUserWidget>(nullptr, TEXT("/Game/DW3/UI/WBP_Intro.WBP_Intro_C"));
	}

	if (WidgetClass)
	{
		ActiveIntroWidget = CreateWidget<UUserWidget>(GetWorld(), WidgetClass);
		if (ActiveIntroWidget)
		{
			ActiveIntroWidget->AddToViewport();
		}
	}

	FTimerHandle IntroTimerHandle;
	GetWorldTimerManager().SetTimer(IntroTimerHandle, this, &ADW3GameFlowController::FinishIntro, 3.0f, false);
}

void ADW3GameFlowController::FinishIntro()
{
	if (ActiveIntroWidget)
	{
		ActiveIntroWidget->RemoveFromParent();
		ActiveIntroWidget = nullptr;
	}

	const FString Message = TEXT("INTRO concluida, indo para TITLE SCREEN");
	UE_LOG(LogDW3Remake, Log, TEXT("%s"), *Message);

	if (GEngine)
	{
		GEngine->AddOnScreenDebugMessage(-1, 5.0f, FColor::Cyan, Message);
	}
}
