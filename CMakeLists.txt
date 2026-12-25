cmake_minimum_required(VERSION 3.22)

project(SpaceWheel VERSION 0.2.1 LANGUAGES C CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

include(FetchContent)
FetchContent_Declare(
    JUCE
    GIT_REPOSITORY https://github.com/juce-framework/JUCE.git
    GIT_TAG 8.0.12
    GIT_SHALLOW ON)
FetchContent_MakeAvailable(JUCE)

juce_add_plugin(SpaceWheel
    COMPANY_NAME "Umberfield Audio"
    PLUGIN_MANUFACTURER_CODE uFx1
    PLUGIN_CODE SpWh
    FORMATS VST3 Standalone AU
    PRODUCT_NAME "SpaceWheel"
    BUNDLE_ID com.ufxaudio.spacewheel
    MICROPHONE_PERMISSION_ENABLED TRUE
    MICROPHONE_PERMISSION_TEXT "SpaceWheel needs your audio input to process it."
    IS_SYNTH FALSE
    NEEDS_MIDI_INPUT FALSE
    NEEDS_MIDI_OUTPUT FALSE
    COPY_PLUGIN_AFTER_BUILD FALSE
    VST3_CATEGORIES Fx Reverb
    ICON_BIG "${CMAKE_CURRENT_SOURCE_DIR}/icon.png"
    ICON_SMALL "${CMAKE_CURRENT_SOURCE_DIR}/icons/icon-small.png")

# JUCE has just made an .ico or .icns from the PNGs. Use the hand-drawn ones instead: they have a simpler drawing for the
# smallest sizes.
get_target_property(APP_ICON_FILE SpaceWheel JUCE_ICON_FILE)
if(APP_ICON_FILE)
    get_filename_component(APP_ICON_EXT "${APP_ICON_FILE}" EXT)
    configure_file("${CMAKE_CURRENT_SOURCE_DIR}/icons/icon${APP_ICON_EXT}" "${APP_ICON_FILE}" COPYONLY)
endif()

juce_add_binary_data(SpaceWheelArt HEADER_NAME SpaceWheelArt.h NAMESPACE SpaceWheelArt SOURCES
    Source/assets/panel.jpg
    Source/assets/nodes.png
    Source/assets/OldStandard-Bold.ttf
    Source/assets/BarlowCondensed-SemiBold.ttf)
set_target_properties(SpaceWheelArt PROPERTIES POSITION_INDEPENDENT_CODE ON)

target_sources(SpaceWheel PRIVATE
    Source/PluginProcessor.cpp
    Source/PluginProcessor.h
    Source/PluginEditor.cpp
    Source/PluginEditor.h
    Source/Look.h
    Source/PrintLook.h
    Source/UserPresets.h
    Source/dsp/WheelDsp.h
    Source/dsp/IrLibrary.h
    Source/dsp/CodedSpace.h)

target_compile_definitions(SpaceWheel PUBLIC
    JUCE_WEB_BROWSER=0
    JUCE_USE_CURL=0
    JUCE_VST3_CAN_REPLACE_VST2=0)

# ASIO drivers in the Windows standalone app. JUCE has shipped the ASIO headers since 8.0.11, so no SDK folder is needed here.
if(WIN32)
    target_compile_definitions(SpaceWheel PUBLIC JUCE_ASIO=1)
endif()

# the standalone program's own window: maximize button, and a corner grip that stops at the edges of the screen
target_sources(SpaceWheel_Standalone PRIVATE Source/StandaloneApp.cpp)
target_compile_definitions(SpaceWheel_Standalone PRIVATE JUCE_USE_CUSTOM_PLUGIN_STANDALONE_APP=1)

target_link_libraries(SpaceWheel
    PRIVATE
        SpaceWheelArt
        juce::juce_audio_utils
        juce::juce_dsp
    PUBLIC
        juce::juce_recommended_config_flags
        juce::juce_recommended_lto_flags
        juce::juce_recommended_warning_flags)

# JUCE-free DSP test (no framework needed)
enable_testing()
add_executable(SpaceWheelDspTest tests/DspTest.cpp)
target_include_directories(SpaceWheelDspTest PRIVATE Source/dsp)
add_test(NAME SpaceWheelDspTest COMMAND SpaceWheelDspTest)
add_executable(SpaceWheelCodedTest tests/CodedTest.cpp)
target_include_directories(SpaceWheelCodedTest PRIVATE Source/dsp)
add_test(NAME SpaceWheelCodedTest COMMAND SpaceWheelCodedTest)
