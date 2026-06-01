// Copyright Epic Games, Inc. All Rights Reserved.

using UnrealBuildTool;

public class DW3Remake : ModuleRules
{
	public DW3Remake(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;

		PublicDependencyModuleNames.AddRange(new string[] {
			"Core",
			"CoreUObject",
			"Engine",
			"InputCore",
			"EnhancedInput",
			"AIModule",
			"StateTreeModule",
			"GameplayStateTreeModule",
			"UMG",
			"Slate",
			"SlateCore"
		});

		PrivateDependencyModuleNames.AddRange(new string[] { });

		PublicIncludePaths.AddRange(new string[] {
			"DW3Remake",
			"DW3Remake/Variant_Platforming",
			"DW3Remake/Variant_Platforming/Animation",
			"DW3Remake/Variant_Combat",
			"DW3Remake/Variant_Combat/AI",
			"DW3Remake/Variant_Combat/Animation",
			"DW3Remake/Variant_Combat/Gameplay",
			"DW3Remake/Variant_Combat/Interfaces",
			"DW3Remake/Variant_Combat/UI",
			"DW3Remake/Variant_SideScrolling",
			"DW3Remake/Variant_SideScrolling/AI",
			"DW3Remake/Variant_SideScrolling/Gameplay",
			"DW3Remake/Variant_SideScrolling/Interfaces",
			"DW3Remake/Variant_SideScrolling/UI"
		});

		// Uncomment if you are using Slate UI
		// PrivateDependencyModuleNames.AddRange(new string[] { "Slate", "SlateCore" });

		// Uncomment if you are using online features
		// PrivateDependencyModuleNames.Add("OnlineSubsystem");

		// To include OnlineSubsystemSteam, add it to the plugins section in your uproject file with the Enabled attribute set to true
	}
}
