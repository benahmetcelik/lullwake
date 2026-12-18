import 'package:audioplayers/audioplayers.dart';
import 'package:flutter/services.dart';

import '../domain/ramp.dart';

abstract class RingAudio {
  Future<void> start(String soundId, double volume);
  Future<void> setVolume(double v);
  Future<void> vibrate(double volume);
  Future<void> stop();
  Future<void> blip(int pad);
}

class FakeRingAudio implements RingAudio {
  final events = <String>[];
  double volume = 0;
  bool playing = false;
  @override
  Future<void> start(String soundId, double volume) async {
    playing = true;
    this.volume = volume;
    events.add('start:$soundId');
  }

  @override
  Future<void> setVolume(double v) async => volume = v;
  @override
  Future<void> vibrate(double volume) async => events.add('vibe');
  @override
  Future<void> stop() async {
    playing = false;
    events.add('stop');
  }

  @override
  Future<void> blip(int pad) async => events.add('pad$pad');
}

class DeviceRingAudio implements RingAudio {
  static const _vibe = MethodChannel('lullwake/vibe');
  AudioPlayer? _p;
  final _pads = <AudioPlayer>[];

  @override
  Future<void> start(String soundId, double volume) async {
    try {
      await stop();
      final p = AudioPlayer();
      _p = p;
      await p.setAudioContext(AudioContext(
        android: const AudioContextAndroid(usageType: AndroidUsageType.alarm, contentType: AndroidContentType.sonification, audioFocus: AndroidAudioFocus.gain),
        iOS: AudioContextIOS(category: AVAudioSessionCategory.playback),
      ));
      await p.setReleaseMode(ReleaseMode.loop);
      await p.setVolume(volume);
      await p.play(AssetSource('audio/$soundId.wav'));
    } catch (_) {}
  }

  // If the ring loop was paused by a focus loss, resume it (an alarm rings until answered).
  void _resumeLoop() {
    final p = _p;
    if (p == null) return;
    Future<void>.delayed(const Duration(milliseconds: 150), () async {
      try {
        if (_p == p && p.state == PlayerState.paused) await p.resume();
      } catch (_) {}
    });
  }

  @override
  Future<void> setVolume(double v) async {
    try {
      if (_p?.state == PlayerState.paused) await _p?.resume();
      await _p?.setVolume(v);
    } catch (_) {}
  }

  @override
  Future<void> vibrate(double volume) async {
    final tier = vibrationTier(volume);
    try {
      // Real vibrator pulse (amplitude grows with the tier); respects nothing but the phone's own vibrate setting.
      await _vibe.invokeMethod<void>('pulse', {'ms': 180 + tier * 120, 'amp': tier == 1 ? 80 : tier == 2 ? 170 : 255});
      return;
    } catch (_) {}
    switch (tier) {
      case 1:
        await HapticFeedback.lightImpact();
      case 2:
        await HapticFeedback.mediumImpact();
      default:
        await HapticFeedback.heavyImpact();
    }
  }

  @override
  Future<void> stop() async {
    try {
      await _p?.stop();
      await _p?.dispose();
    } catch (_) {}
    _p = null;
  }

  @override
  Future<void> blip(int pad) async {
    try {
      final p = AudioPlayer();
      _pads.add(p);
      // Pad notes must never take audio focus from the ringing alarm.
      await p.setAudioContext(AudioContext(
        android: const AudioContextAndroid(usageType: AndroidUsageType.alarm, contentType: AndroidContentType.sonification, audioFocus: AndroidAudioFocus.none),
        iOS: AudioContextIOS(category: AVAudioSessionCategory.playback, options: const {AVAudioSessionOptions.mixWithOthers}),
      ));
      await p.setVolume(0.8);
      await p.play(AssetSource('audio/pad_$pad.wav'));
      _resumeLoop();
      p.onPlayerComplete.first.then((_) {
        p.dispose();
        _pads.remove(p);
      });
    } catch (_) {}
  }
}
