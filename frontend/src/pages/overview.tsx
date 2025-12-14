import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { TrendingUp, TrendingDown, AlertTriangle, Users, MessageSquare, Heart } from 'lucide-react';
import { useDashboardSummary, useDashboardTrends } from '@/hooks/use-dashboard';
import { useRisks } from '@/hooks/use-risks';
import { ComposedChart, Line, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts';
import { Badge } from '@/components/ui/badge';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Skeleton } from '@/components/ui/skeleton';
import { useWebSocketEvent } from '@/contexts/WebSocketContext';
import { useCallback } from 'react';

export default function Overview() {
  const { data: summary, loading: summaryLoading, error: summaryError, refetch: refetchSummary } = useDashboardSummary();
  const { data: trends, loading: trendsLoading, error: trendsError, refetch: refetchTrends } = useDashboardTrends();
  const { data: risksData, loading: risksLoading, error: risksError, refetch: refetchRisks } = useRisks();

  // Handle real-time updates
  const handleNewMention = useCallback(() => {
    // Refresh summary data when new mentions arrive
    refetchSummary?.();
    refetchTrends?.();
  }, [refetchSummary, refetchTrends]);

  const handleNewRisk = useCallback(() => {
    // Refresh risks and summary when new risk is detected
    refetchRisks?.();
    refetchSummary?.();
  }, [refetchRisks, refetchSummary]);

  const handlePartnerUpdated = useCallback(() => {
    // Refresh summary when partner metrics update
    refetchSummary?.();
  }, [refetchSummary]);

  // Calculate average sentiment
  const averageSentiment = trends && trends.length > 0
    ? Math.round((trends.reduce((acc, curr) => acc + curr.sentiment, 0) / trends.length) * 100) / 100
    : 0;

  // Subscribe to WebSocket events
  useWebSocketEvent('new_mention', handleNewMention);
  useWebSocketEvent('new_risk', handleNewRisk);
  useWebSocketEvent('risk_updated', handleNewRisk);
  useWebSocketEvent('partner_updated', handlePartnerUpdated);


  // Show error state
  if (summaryError || trendsError || risksError) {
    return (
      <div className="space-y-6">
        <Alert variant="destructive">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            Failed to load dashboard data. Please try again later.
            {summaryError && <div className="text-xs mt-1">Summary: {summaryError.detail}</div>}
            {trendsError && <div className="text-xs mt-1">Trends: {trendsError.detail}</div>}
            {risksError && <div className="text-xs mt-1">Risks: {risksError.detail}</div>}
          </AlertDescription>
        </Alert>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Dashboard Overview</h1>
        <p className="text-muted-foreground mt-1">
          Real-time market intelligence and social monitoring
        </p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Social Mentions</CardTitle>
            <MessageSquare className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {summaryLoading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{summary?.social_mentions || 0}</div>
                <p className="text-xs text-muted-foreground flex items-center mt-1">
                  <TrendingUp className="h-3 w-3 mr-1 text-green-500" />
                  Total analyzed mentions
                </p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Average Sentiment</CardTitle>
            <Heart className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {summaryLoading || trendsLoading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{averageSentiment}</div>
                <p className="text-xs text-muted-foreground flex items-center mt-1">
                  Based on recent trends
                </p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Recent Risks</CardTitle>
            <AlertTriangle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {summaryLoading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{summary?.active_risks || 0}</div>
                <p className="text-xs text-muted-foreground flex items-center mt-1">
                  {summary?.active_risks && summary.active_risks > 0 ? (
                    <>
                      <TrendingDown className="h-3 w-3 mr-1 text-red-500" />
                      Requires attention
                    </>
                  ) : (
                    'All clear'
                  )}
                </p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Active Partners</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {summaryLoading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{summary?.partner_alignments || 0}</div>
                <p className="text-xs text-muted-foreground flex items-center mt-1">
                  Partner alignments
                </p>
              </>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Sentiment & Volume Trends</CardTitle>
            <CardDescription>Daily sentiment score and volume</CardDescription>
          </CardHeader>
          <CardContent>
            {trendsLoading ? (
              <Skeleton className="h-[300px] w-full" />
            ) : trends && trends.length > 0 ? (
              <ResponsiveContainer width="100%" height={300}>
                <ComposedChart data={trends}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="date" tick={{ fontSize: 12 }} tickFormatter={(value) => new Date(value).toLocaleDateString()} />
                  <YAxis yAxisId="left" />
                  <YAxis yAxisId="right" orientation="right" />
                  <Tooltip labelFormatter={(value) => new Date(value).toLocaleDateString()} />
                  <Legend />
                  <Bar yAxisId="right" dataKey="volume" fill="#8884d8" name="Volume" />
                  <Line yAxisId="left" type="monotone" dataKey="sentiment" stroke="#28A745" strokeWidth={2} name="Sentiment" />
                </ComposedChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-[300px] flex items-center justify-center text-muted-foreground">
                No trend data available
              </div>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Top Keywords</CardTitle>
            <CardDescription>Most mentioned keywords</CardDescription>
          </CardHeader>
          <CardContent>
            {summaryLoading ? (
              <div className="space-y-3">
                {[1, 2, 3, 4, 5].map((i) => (
                  <Skeleton key={i} className="h-12 w-full" />
                ))}
              </div>
            ) : summary?.top_keywords && summary.top_keywords.length > 0 ? (
              <div className="space-y-3">
                {summary.top_keywords.slice(0, 5).map((keyword, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <span className="text-sm font-medium">{keyword}</span>
                  </div>
                ))}
              </div>
            ) : (
              <div className="h-[300px] flex items-center justify-center text-muted-foreground">
                No keyword data available
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Recent Activity */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card className="lg:col-span-2">
          <CardHeader>
            <CardTitle>Active Risks</CardTitle>
            <CardDescription>Risks requiring attention</CardDescription>
          </CardHeader>
          <CardContent>
            {risksLoading ? (
              <div className="space-y-3">
                {[1, 2, 3, 4, 5].map((i) => (
                  <Skeleton key={i} className="h-16 w-full" />
                ))}
              </div>
            ) : risksData && risksData.length > 0 ? (
              <div className="space-y-4">
                {risksData.slice(0, 5).map((risk) => (
                  <div key={risk.id || risk._id} className="flex items-start gap-3 pb-3 border-b last:border-0">
                    <Badge variant={
                      risk.severity === 'critical' ? 'destructive' :
                      risk.severity === 'high' ? 'destructive' :
                      risk.severity === 'medium' ? 'default' :
                      'secondary'
                    }>
                      {risk.severity}
                    </Badge>
                    <div className="flex-1">
                      <p className="text-sm font-medium">{risk.title}</p>
                      <p className="text-xs text-muted-foreground mt-1">{risk.description}</p>
                      <p className="text-xs text-muted-foreground mt-1">
                        {risk.category} • {risk.status}
                      </p>
                    </div>
                  </div>
                ))}
              </div>
            ) : (
              <div className="text-center text-muted-foreground py-8">
                No active risks
              </div>
            )}
          </CardContent>
        </Card>
      </div>
    </div>
  );
}