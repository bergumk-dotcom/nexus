import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { useState } from 'react';
import { useMentions } from '@/hooks/use-insights';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { MessageSquare, TrendingUp, Star, AlertTriangle, Search } from 'lucide-react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Skeleton } from '@/components/ui/skeleton';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';

export default function SocialMonitoring() {
  const [selectedPlatform, setSelectedPlatform] = useState<string>('all');
  const [selectedSentiment, setSelectedSentiment] = useState<string>('all');
  const [searchQuery, setSearchQuery] = useState('AI');
  const [searchInput, setSearchInput] = useState('AI');

  const { data: mentions, loading, error } = useMentions({
    query: searchQuery,
    platform: selectedPlatform && selectedPlatform !== 'all' ? (selectedPlatform as 'twitter' | 'linkedin' | 'reddit' | 'news') : undefined,
    sentiment: selectedSentiment && selectedSentiment !== 'all' ? (selectedSentiment as 'positive' | 'negative' | 'neutral') : undefined,
    limit: 50,
  });

  // Debug logging
  if (import.meta.env.DEV) {
    console.log('SocialMonitoring render:', { mentions, loading, error });
  }

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    if (searchInput.trim()) {
      setSearchQuery(searchInput.trim());
    }
  };

  // Calculate platform distribution
  const platformCounts = (mentions || []).reduce((acc, m) => {
    if (!m || !m.platform) return acc;
    const platform = m.platform;
    acc[platform] = (acc[platform] || 0) + 1;
    return acc;
  }, {} as Record<string, number>);

  const platformData = Object.entries(platformCounts).map(([platform, count]) => ({
    platform,
    count
  }));

  const getSentimentColor = (sentiment: string) => {
    switch (sentiment) {
      case 'positive': return 'default';
      case 'negative': return 'destructive';
      default: return 'secondary';
    }
  };

  // Show error state
  if (error) {
    return (
      <div className="space-y-6">
        <Alert variant="destructive">
          <AlertTriangle className="h-4 w-4" />
          <AlertDescription>
            Failed to load social monitoring data. Please try again later.
            <div className="text-xs mt-1">{error.detail}</div>
          </AlertDescription>
        </Alert>
      </div>
    );
  }

  const filteredMentions = mentions || [];
  const positiveMentions = filteredMentions.filter(m => m.sentiment === 'positive');
  const negativeMentions = filteredMentions.filter(m => m.sentiment === 'negative');
  const neutralMentions = filteredMentions.filter(m => m.sentiment === 'neutral');

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Social Media Monitoring</h1>
          <p className="text-muted-foreground mt-1">
            Track brand mentions across social platforms
          </p>
        </div>
        <div className="flex gap-2">
          <Select value={selectedPlatform} onValueChange={setSelectedPlatform}>
            <SelectTrigger className="w-[180px]">
              <SelectValue placeholder="All Platforms" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All Platforms</SelectItem>
              <SelectItem value="twitter">Twitter/X</SelectItem>
              <SelectItem value="linkedin">LinkedIn</SelectItem>
              <SelectItem value="facebook">Facebook</SelectItem>
              <SelectItem value="reddit">Reddit</SelectItem>
            </SelectContent>
          </Select>
          <Select value={selectedSentiment} onValueChange={setSelectedSentiment}>
            <SelectTrigger className="w-[180px]">
              <SelectValue placeholder="All Sentiments" />
            </SelectTrigger>
            <SelectContent>
              <SelectItem value="all">All Sentiments</SelectItem>
              <SelectItem value="positive">Positive</SelectItem>
              <SelectItem value="negative">Negative</SelectItem>
              <SelectItem value="neutral">Neutral</SelectItem>
            </SelectContent>
          </Select>
        </div>
      </div>

      {/* Search Bar */}
      <Card>
        <CardContent className="pt-6">
          <form onSubmit={handleSearch} className="flex gap-2">
            <div className="relative flex-1">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-muted-foreground" />
              <Input
                type="text"
                placeholder="Search mentions..."
                value={searchInput}
                onChange={(e) => setSearchInput(e.target.value)}
                className="pl-10"
              />
            </div>
            <Button type="submit">Search</Button>
          </form>
        </CardContent>
      </Card>

      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Total Mentions</CardTitle>
            <MessageSquare className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">{filteredMentions.length}</div>
                <p className="text-xs text-muted-foreground mt-1">
                  Total loaded
                </p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Influencers</CardTitle>
            <Star className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">
                  {filteredMentions.filter(m => m.is_influencer).length}
                </div>
                <p className="text-xs text-muted-foreground mt-1">Verified accounts</p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Engagement</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">
                  --
                </div>
                <p className="text-xs text-muted-foreground mt-1">Avg engagement rate</p>
              </>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Positive Rate</CardTitle>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-8 w-20" />
            ) : (
              <>
                <div className="text-2xl font-bold">
                  {filteredMentions.length > 0
                    ? Math.round((positiveMentions.length / filteredMentions.length) * 100)
                    : 0}%
                </div>
                <p className="text-xs text-muted-foreground mt-1">Positive sentiment</p>
              </>
            )}
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Mentions by Platform</CardTitle>
            <CardDescription>Distribution across social channels</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <Skeleton className="h-[300px] w-full" />
            ) : platformData.length > 0 ? (
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={platformData}>
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis dataKey="platform" />
                  <YAxis />
                  <Tooltip />
                  <Bar dataKey="count" fill="#0066CC" />
                </BarChart>
              </ResponsiveContainer>
            ) : (
              <div className="h-[300px] flex items-center justify-center text-muted-foreground">
                No platform data available
              </div>
            )}
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>Sentiment Distribution</CardTitle>
            <CardDescription>Breakdown by sentiment</CardDescription>
          </CardHeader>
          <CardContent>
            {loading ? (
              <div className="space-y-4">
                {[1, 2, 3].map((i) => (
                  <Skeleton key={i} className="h-16 w-full" />
                ))}
              </div>
            ) : (
              <div className="space-y-4">
                <div className="flex items-center justify-between p-3 border rounded-lg">
                  <div className="flex items-center gap-2">
                    <Badge variant="default">Positive</Badge>
                    <span className="text-sm text-muted-foreground">
                      {filteredMentions.length > 0
                        ? Math.round((positiveMentions.length / filteredMentions.length) * 100)
                        : 0}%
                    </span>
                  </div>
                  <span className="text-2xl font-bold">{positiveMentions.length}</span>
                </div>
                <div className="flex items-center justify-between p-3 border rounded-lg">
                  <div className="flex items-center gap-2">
                    <Badge variant="secondary">Neutral</Badge>
                    <span className="text-sm text-muted-foreground">
                      {filteredMentions.length > 0
                        ? Math.round((neutralMentions.length / filteredMentions.length) * 100)
                        : 0}%
                    </span>
                  </div>
                  <span className="text-2xl font-bold">{neutralMentions.length}</span>
                </div>
                <div className="flex items-center justify-between p-3 border rounded-lg">
                  <div className="flex items-center gap-2">
                    <Badge variant="destructive">Negative</Badge>
                    <span className="text-sm text-muted-foreground">
                      {filteredMentions.length > 0
                        ? Math.round((negativeMentions.length / filteredMentions.length) * 100)
                        : 0}%
                    </span>
                  </div>
                  <span className="text-2xl font-bold">{negativeMentions.length}</span>
                </div>
              </div>
            )}
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Social Mentions Feed</CardTitle>
          <CardDescription>
            {loading ? 'Loading...' : `${filteredMentions.length} mentions for "${searchQuery}"`}
          </CardDescription>
        </CardHeader>
        <CardContent>
          <Tabs defaultValue="all">
            <TabsList>
              <TabsTrigger value="all">All ({filteredMentions.length})</TabsTrigger>
              <TabsTrigger value="positive">Positive ({positiveMentions.length})</TabsTrigger>
              <TabsTrigger value="negative">Negative ({negativeMentions.length})</TabsTrigger>
              <TabsTrigger value="neutral">Neutral ({neutralMentions.length})</TabsTrigger>
            </TabsList>
            
            <TabsContent value="all" className="space-y-4 mt-4">
              {loading ? (
                <div className="space-y-4">
                  {[1, 2, 3, 4, 5].map((i) => (
                    <Skeleton key={i} className="h-24 w-full" />
                  ))}
                </div>
              ) : filteredMentions.length > 0 ? (
                filteredMentions.map((mention) => (
                  <div key={mention.id || mention._id} className="p-4 border rounded-lg">
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Badge variant={getSentimentColor(mention.sentiment)}>
                          {mention.sentiment}
                        </Badge>
                        <Badge variant="outline">{mention.platform}</Badge>
                        {mention.is_influencer && (
                          <Badge variant="secondary" className="text-xs">
                            Influencer
                          </Badge>
                        )}
                      </div>
                      <span className="text-xs text-muted-foreground">
                        {new Date(mention.timestamp).toLocaleString()}
                      </span>
                    </div>
                    <p className="text-sm mb-2">{mention.content}</p>
                    <div className="flex items-center gap-4 text-xs text-muted-foreground">
                      <span>{mention.author}</span>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center text-muted-foreground py-8">
                  No mentions found
                </div>
              )}
            </TabsContent>

            <TabsContent value="positive" className="space-y-4 mt-4">
              {loading ? (
                <div className="space-y-4">
                  {[1, 2, 3].map((i) => (
                    <Skeleton key={i} className="h-24 w-full" />
                  ))}
                </div>
              ) : positiveMentions.length > 0 ? (
                positiveMentions.map((mention) => (
                  <div key={mention.id || mention._id} className="p-4 border rounded-lg">
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Badge variant="default">positive</Badge>
                        <Badge variant="outline">{mention.platform}</Badge>
                      </div>
                      <span className="text-xs text-muted-foreground">
                        {new Date(mention.timestamp).toLocaleString()}
                      </span>
                    </div>
                    <p className="text-sm mb-2">{mention.content}</p>
                    <div className="flex items-center gap-4 text-xs text-muted-foreground">
                      <span>{mention.author}</span>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center text-muted-foreground py-8">
                  No positive mentions found
                </div>
              )}
            </TabsContent>

            <TabsContent value="negative" className="space-y-4 mt-4">
              {loading ? (
                <div className="space-y-4">
                  {[1, 2, 3].map((i) => (
                    <Skeleton key={i} className="h-24 w-full" />
                  ))}
                </div>
              ) : negativeMentions.length > 0 ? (
                negativeMentions.map((mention) => (
                  <div key={mention.id || mention._id} className="p-4 border rounded-lg">
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Badge variant="destructive">negative</Badge>
                        <Badge variant="outline">{mention.platform}</Badge>
                      </div>
                      <span className="text-xs text-muted-foreground">
                        {new Date(mention.timestamp).toLocaleString()}
                      </span>
                    </div>
                    <p className="text-sm mb-2">{mention.content}</p>
                    <div className="flex items-center gap-4 text-xs text-muted-foreground">
                      <span>{mention.author}</span>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center text-muted-foreground py-8">
                  No negative mentions found
                </div>
              )}
            </TabsContent>

            <TabsContent value="neutral" className="space-y-4 mt-4">
              {loading ? (
                <div className="space-y-4">
                  {[1, 2, 3].map((i) => (
                    <Skeleton key={i} className="h-24 w-full" />
                  ))}
                </div>
              ) : neutralMentions.length > 0 ? (
                neutralMentions.map((mention) => (
                  <div key={mention.id || mention._id} className="p-4 border rounded-lg">
                    <div className="flex items-start justify-between mb-2">
                      <div className="flex items-center gap-2">
                        <Badge variant="secondary">neutral</Badge>
                        <Badge variant="outline">{mention.platform}</Badge>
                      </div>
                      <span className="text-xs text-muted-foreground">
                        {new Date(mention.timestamp).toLocaleString()}
                      </span>
                    </div>
                    <p className="text-sm mb-2">{mention.content}</p>
                    <div className="flex items-center gap-4 text-xs text-muted-foreground">
                      <span>{mention.author}</span>
                    </div>
                  </div>
                ))
              ) : (
                <div className="text-center text-muted-foreground py-8">
                  No neutral mentions found
                </div>
              )}
            </TabsContent>
          </Tabs>
        </CardContent>
      </Card>
    </div>
  );
}