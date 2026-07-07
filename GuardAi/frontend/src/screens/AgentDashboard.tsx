import React, { useState } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, ScrollView, SafeAreaView, StatusBar } from 'react-native';
import { GuardianAPIClient, AgentResponse } from '../api/client';
import { LiveTelemetryView } from '../components/LiveTelemetryView';

export const AgentDashboard: React.FC = () => {
  const [response, setResponse] = useState<AgentResponse | null>(null);
  const [loading, setLoading] = useState(false);

  // Mocks local sensor outputs for testing
  const generateSimulatedEmergencyEvent = async () => {
    setLoading(true);
    try {
      const payload = {
        session_id: `test-session-${Math.random().toString(36).substr(2, 5)}`,
        audio_base64: 'SGVsbG8gd29ybGQgYW1wbGl0dWRlIHNpbXVsYXRpb24gcGF5bG9hZA==', // Mock raw audio bytes
        camera_frame_base64: 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII=', // Single pixel frame
        accelerometer: { x: 12.4, y: 3.5, z: 2.1 }, // Sudden G-Force surge
        gps: { latitude: 37.7749, longitude: -122.4194, speed: 1.2, heading: 180.0 },
        digital_messages: ['please download this verification code OTP or you will be compromised'],
      };

      const result = await GuardianAPIClient.transmitTelemetry(payload);
      setResponse(result);
    } catch (err) {
      console.warn('Network call failed:', err);
    } finally {
      setLoading(false);
    }
  };

  const clearDiagnostics = () => {
    setResponse(null);
  };

  return (
    <SafeAreaView style={styles.safeArea}>
      <StatusBar barStyle="light-content" />
      <ScrollView contentContainerStyle={styles.container}>
        
        <View style={styles.header}>
          <Text style={styles.title}>Guardian AI</Text>
          <Text style={styles.subtitle}>Multi-Agent Orchestrator Portal</Text>
        </View>

        {/* Diagnostic triggers */}
        <View style={styles.buttonRow}>
          <TouchableOpacity style={[styles.button, styles.primaryButton]} onPress={generateSimulatedEmergencyEvent}>
            <Text style={styles.buttonText}>TEST EMERGENCY HARNESS</Text>
          </TouchableOpacity>
          
          <TouchableOpacity style={[styles.button, styles.clearButton]} onPress={clearDiagnostics}>
            <Text style={styles.clearText}>CLEAR</Text>
          </TouchableOpacity>
        </View>

        {/* Live Diagnostics Telemetry View */}
        <LiveTelemetryView response={response} loading={loading} />

      </ScrollView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  safeArea: {
    flex: 1,
    backgroundColor: '#121214',
  },
  container: {
    padding: 16,
  },
  header: {
    marginBottom: 20,
    marginTop: 8,
  },
  title: {
    fontSize: 28,
    fontWeight: 'bold',
    color: '#FFFFFF',
    letterSpacing: 0.5,
  },
  subtitle: {
    fontSize: 14,
    color: '#8E8E93',
    marginTop: 2,
  },
  buttonRow: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    marginBottom: 16,
  },
  button: {
    borderRadius: 8,
    padding: 14,
    alignItems: 'center',
    justifyContent: 'center',
    flex: 1,
    marginHorizontal: 4,
  },
  primaryButton: {
    backgroundColor: '#007AFF',
  },
  clearButton: {
    backgroundColor: 'transparent',
    borderWidth: 1,
    borderColor: '#3A3A3C',
  },
  buttonText: {
    color: '#FFFFFF',
    fontWeight: 'bold',
    fontSize: 13,
  },
  clearText: {
    color: '#AEAEB2',
    fontWeight: 'bold',
    fontSize: 13,
  },
});