import React from 'react';
import { StyleSheet, Text, View, ActivityIndicator } from 'react-native';
import { AgentResponse } from '../api/client';

interface Props {
  response: AgentResponse | null;
  loading: boolean;
}

export const LiveTelemetryView: React.FC<Props> = ({ response, loading }) => {
  if (loading) {
    return (
      <View style={styles.loadingContainer}>
        <ActivityIndicator size="large" color="#007AFF" />
        <Text style={styles.loadingText}>Processing telemetry across AI safety agents...</Text>
      </View>
    );
  }

  if (!response) {
    return (
      <View style={styles.placeholderContainer}>
        <Text style={styles.placeholderText}>Standing by for sensor telemetry data streams...</Text>
      </View>
    );
  }

  const { threat_fusion, reasoning, actions } = response;

  const getFusionColor = () => {
    if (threat_fusion.fused_score > 60) return '#FF3B30';
    if (threat_fusion.fused_score > 30) return '#FF9500';
    return '#34C759';
  };

  return (
    <View style={styles.container}>
      {/* Header section displaying fused threat levels */}
      <View style={[styles.card, { borderColor: getFusionColor(), borderWidth: 2 }]}>
        <Text style={styles.cardHeader}>THREAT FUSION ASSESSMENT</Text>
        <Text style={[styles.scoreValue, { color: getFusionColor() }]}>
          {threat_fusion.fused_score} / 100
        </Text>
        <Text style={styles.detailsText}>
          Indicators Identified: {threat_fusion.risk_indicators.join(', ') || 'No hostile patterns'}
        </Text>
      </View>

      {/* Structured agent decision evaluations */}
      <View style={styles.card}>
        <Text style={styles.cardHeader}>AI REASONING OUTPUT</Text>
        <Text style={styles.verdictTitle}>
          Action Choice: <Text style={styles.boldText}>{reasoning.action}</Text> ({reasoning.confidence}% confidence)
        </Text>
        <Text style={styles.reasonText}>{reasoning.reason}</Text>
      </View>

      {/* Resulting safety engine actions */}
      <View style={[styles.card, actions.dispatched && styles.sosActiveCard]}>
        <Text style={styles.cardHeader}>SAFETY ENGINE DISPATCH</Text>
        <Text style={styles.detailsText}>
          Status: {actions.dispatched ? '🔴 ALERTS EN ROUTE' : '🟢 STANDBY ACTIVE'}
        </Text>
        {actions.dispatched && (
          <Text style={styles.detailsText}>
            Triggered Dispatch Channels: {actions.channels_notified.join(', ')}
          </Text>
        )}
      </View>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    marginVertical: 12,
  },
  loadingContainer: {
    padding: 24,
    alignItems: 'center',
  },
  loadingText: {
    color: '#8E8E93',
    fontSize: 14,
    marginTop: 8,
  },
  placeholderContainer: {
    padding: 32,
    alignItems: 'center',
  },
  placeholderText: {
    color: '#55555C',
    fontStyle: 'italic',
  },
  card: {
    backgroundColor: '#1C1C1E',
    borderRadius: 12,
    padding: 16,
    marginBottom: 12,
    borderColor: '#2C2C2E',
    borderWidth: 1,
  },
  cardHeader: {
    fontSize: 12,
    color: '#8E8E93',
    fontWeight: 'bold',
    letterSpacing: 1.0,
    marginBottom: 8,
  },
  scoreValue: {
    fontSize: 36,
    fontWeight: 'bold',
  },
  detailsText: {
    color: '#E5E5EA',
    fontSize: 14,
    marginTop: 4,
  },
  verdictTitle: {
    color: '#FFFFFF',
    fontSize: 16,
    marginBottom: 6,
  },
  boldText: {
    fontWeight: 'bold',
  },
  reasonText: {
    color: '#AEAEB2',
    fontSize: 14,
  },
  sosActiveCard: {
    borderColor: '#FF3B30',
    backgroundColor: 'rgba(255,59,48,0.1)',
  },
});