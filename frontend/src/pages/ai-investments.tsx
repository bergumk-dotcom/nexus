import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { useInvestments } from '@/hooks/use-investments';
import { Badge } from '@/components/ui/badge';
import { Lightbulb, TrendingUp, DollarSign, Target, AlertTriangle, Download } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ScatterChart, Scatter, ZAxis } from 'recharts';
import { Button } from '@/components/ui/button';
import { Skeleton } from '@/components/ui/skeleton';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useState } from 'react';
import { useToast } from '@/hooks/use-toast';
import * as exportsService from '@/services/exports';

export default function AIInvestments() {
  const { toast } = useToast();
  const [isExporting, setIsExporting] = useState(false);
  const { data: investments, loading, error } = useInvestments();

  const items = investments || [];

  // Calculate totals
  const totalInvestment = items.reduce((acc, inv) => acc + (inv.investment_amount || 0), 0);
  const avgRoi = items.length > 0
    ? Math.round(items.reduce((acc, inv) => acc + inv.roi, 0) / items.length)
    : 0;
  const highRoi = items.filter(inv => inv.roi >= 15).length;

  const handleExport = async () => {
    setIsExporting(true);
    try {
      await exportsService.exportInvestments('csv');
      toast({
        title: 'Export Successful',
        description: 'Investments data has been exported',
      });
    } catch (error: any) {
      toast({
        title: 'Export Failed',
        description: error.detail || 'Failed to export data',
        variant: 'destructive',
      });
    } finally {
      setIsExporting(false);
    }
  };

  // Show error state
  if (error) {
    return (
      <div className="space-y-6">
        <Alert variant="destructive">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            Failed to load AI investments data. Please try again later.
            <div className="text-xs mt-1">{error.detail}</div>
          </AlertDescription>
        </Alert>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">AI Investment Intelligence</h1>
          <p className="text-muted-foreground mt-1">
            Track AI-identified investment opportunities and strategic insights
          </p>
        </div>
        <Button onClick={handleExport} disabled={isExporting}>
          <Download className="mr-2 h-4 w-4" />
          {isExporting ? 'Exporting...' : 'Export Investments'}
        </Button>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Value</CardTitle>
            <DollarSign className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">
                  ${(totalInvestment / 1000000).toFixed(1)}M
                </div>
                <p className="text-xs text-muted-foreground mt-1">
                  Estimated opportunity value
                </p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Avg ROI</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{avgRoi}%</div>
                <p className="text-xs text-muted-foreground mt-1">Average Return on Investment</p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Opportunities</CardTitle>
            <Lightbulb className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{items.length}</div>
                <p className="text-xs text-muted-foreground mt-1">AI-identified opportunities</p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">High ROI</CardTitle>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{highRoi}</div>
                <p className="text-xs text-muted-foreground mt-1">ROI ≥ 15%</p>
              </>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Investment by Type</CardTitle>
            <CardDescription>Opportunities by investment type</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-[350px] w-full" />
            ) : items.length > 0 ? (
              <ResponsiveContainer width="100%" height={350}>
                <BarChart data={items.slice(0, 10)}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="technology" tick={{ fontSize: 10 }} angle={-45} textAnchor="end" height={100} />
                  <YAxis />
                  <Tooltip formatter={(value: number) => `$${(value / 1000000).toFixed(2)}M`} />
                  <Bar dataKey="investment_amount" fill="#0066CC" />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-[350px] flex items-center justify-center text-muted-foreground">
                No investment data available
              </div>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Confidence vs Value</CardTitle>
            <CardDescription>Investment opportunity analysis</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-[350px] w-full" />
            ) : items.length > 0 ? (
              <ResponsiveContainer width="100%" height={350}>
                <ScatterChart>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" dataKey="investment_amount" name="Value" unit="$" tick={{ fontSize: 10 }} />
                  <YAxis type="number" dataKey="roi" name="ROI" unit="%" domain={[0, 100]} />
                  <ZAxis range={[100, 400]} />
                  <Tooltip cursor={{ strokeDasharray: '3 3' }} />
                  <Scatter name="Opportunities" data={items} fill="#0066CC" />
                </ScatterChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-[350px] flex items-center justify-center text-muted-foreground">
                No scatter data available
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      {/* Investment Opportunities */}
      <Card>
        <CardHeader>
          <CardTitle>AI Investment Opportunities</CardTitle>
          <CardDescription>AI-identified strategic investment opportunities</CardDescription>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-4">
              {[1, 2, 3, 4, 5].map((i) => (
                <Skeleton key={i} className="h-32 w-full" />
              ))}
            </div>
          ) : items.length > 0 ? (
            <div className="space-y-4">
              {items.map((investment) => (
                <div key={investment.id || investment._id} className="p-4 border rounded-lg">
                  <div className="flex items-start justify-between mb-3">
                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-2">
                        <h3 className="font-semibold">{investment.technology}</h3>
                        <Badge variant={
                          investment.roi >= 15 ? 'default' :
                          investment.roi >= 10 ? 'secondary' :
                          'outline'
                        }>
                          {investment.roi}% ROI
                        </Badge>
                        <Badge variant="outline">{investment.maturity_level}</Badge>
                      </div>
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-3">
                        <div>
                          <p className="text-xs text-muted-foreground">Investment Amount</p>
                          <p className="text-sm font-medium">
                            {investment.investment_amount
                              ? `$${(investment.investment_amount / 1000000).toFixed(2)}M`
                              : 'N/A'}
                          </p>
                        </div>
                        <div>
                          <p className="text-xs text-muted-foreground">ROI</p>
                          <p className="text-sm font-medium text-green-600">
                            {investment.roi}%
                          </p>
                        </div>
                        <div>
                          <p className="text-xs text-muted-foreground">Maturity</p>
                          <p className="text-sm font-medium capitalize">
                            {investment.maturity_level}
                          </p>
                        </div>
                        <div>
                          <p className="text-xs text-muted-foreground">Identified</p>
                          <p className="text-sm font-medium">
                            {new Date(investment.timestamp).toLocaleDateString()}
                          </p>
                        </div>
                      </div>
                    </div>
                    <Button size="sm">
                      View Analysis
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center text-muted-foreground py-8">
              No investment opportunities found
            </div>
          )}
        </CardContent>
      </Card>

      {/* Investment Type Distribution */}
      <Card>
        <CardHeader>
          <CardTitle>Investment Type Distribution</CardTitle>
          <CardDescription>Breakdown by opportunity type</CardDescription>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="space-y-4">
              {[1, 2, 3, 4].map((i) => (
                <Skeleton key={i} className="h-16 w-full" />
              ))}
            </div>
          ) : (
            <div className="space-y-4">
              {['startup', 'technology', 'market', 'partnership'].map((type) => {
                const count = investments.filter(inv => inv.investment_type === type).length;
                const totalValue = investments
                  .filter(inv => inv.investment_type === type)
                  .reduce((acc, inv) => acc + (inv.estimated_value || 0), 0);
                
                return (
                  <div key={type} className="flex items-center justify-between p-3 border rounded-lg">
                    <div className="flex items-center gap-2">
                      <Badge variant="outline" className="capitalize">{type}</Badge>
                      <span className="text-sm text-muted-foreground">
                        {count} opportunities
                      </span>
                    </div>
                    <div className="text-right">
                      <span className="text-lg font-bold">
                        ${(totalValue / 1000000).toFixed(1)}M
                      </span>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}