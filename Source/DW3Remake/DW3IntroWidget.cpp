// Copyright Epic Games, Inc. All Rights Reserved.

#include "DW3IntroWidget.h"

#include "Blueprint/WidgetTree.h"
#include "Components/Border.h"
#include "Components/CanvasPanel.h"
#include "Components/CanvasPanelSlot.h"
#include "Components/TextBlock.h"

void UDW3IntroWidget::NativeConstruct()
{
	Super::NativeConstruct();

	if (!WidgetTree || WidgetTree->RootWidget)
	{
		return;
	}

	UCanvasPanel* RootCanvas = WidgetTree->ConstructWidget<UCanvasPanel>(UCanvasPanel::StaticClass(), TEXT("RootCanvas"));
	WidgetTree->RootWidget = RootCanvas;

	UBorder* Background = WidgetTree->ConstructWidget<UBorder>(UBorder::StaticClass(), TEXT("BlackBackground"));
	Background->SetBrushColor(FLinearColor::Black);

	UCanvasPanelSlot* BackgroundSlot = RootCanvas->AddChildToCanvas(Background);
	BackgroundSlot->SetAnchors(FAnchors(0.0f, 0.0f, 1.0f, 1.0f));
	BackgroundSlot->SetOffsets(FMargin(0.0f));

	UTextBlock* TitleText = WidgetTree->ConstructWidget<UTextBlock>(UTextBlock::StaticClass(), TEXT("TitleText"));
	TitleText->SetText(FText::FromString(TEXT("DIGIMON WORLD 3")));
	TitleText->SetColorAndOpacity(FSlateColor(FLinearColor::White));
	FSlateFontInfo TitleFont = TitleText->GetFont();
	TitleFont.Size = 72;
	TitleText->SetFont(TitleFont);
	TitleText->SetJustification(ETextJustify::Center);

	UCanvasPanelSlot* TitleSlot = RootCanvas->AddChildToCanvas(TitleText);
	TitleSlot->SetAnchors(FAnchors(0.5f, 0.5f));
	TitleSlot->SetAlignment(FVector2D(0.5f, 0.5f));
	TitleSlot->SetAutoSize(true);
	TitleSlot->SetPosition(FVector2D(0.0f, -30.0f));

	UTextBlock* SubtitleText = WidgetTree->ConstructWidget<UTextBlock>(UTextBlock::StaticClass(), TEXT("SubtitleText"));
	SubtitleText->SetText(FText::FromString(TEXT("REMAKE")));
	SubtitleText->SetColorAndOpacity(FSlateColor(FLinearColor(0.3f, 0.6f, 1.0f, 1.0f)));
	FSlateFontInfo SubtitleFont = SubtitleText->GetFont();
	SubtitleFont.Size = 32;
	SubtitleText->SetFont(SubtitleFont);
	SubtitleText->SetJustification(ETextJustify::Center);

	UCanvasPanelSlot* SubtitleSlot = RootCanvas->AddChildToCanvas(SubtitleText);
	SubtitleSlot->SetAnchors(FAnchors(0.5f, 0.5f));
	SubtitleSlot->SetAlignment(FVector2D(0.5f, 0.5f));
	SubtitleSlot->SetAutoSize(true);
	SubtitleSlot->SetPosition(FVector2D(0.0f, 50.0f));
}
