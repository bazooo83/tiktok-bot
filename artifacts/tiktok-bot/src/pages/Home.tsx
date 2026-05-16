import React, { useState } from "react";
import { useReplyToComment, useGenerateCaption, useGenerateIdeas } from "@workspace/api-client-react";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";
import { Input } from "@/components/ui/input";
import { useToast } from "@/hooks/use-toast";
import { MessageSquare, Hash, Flame, Sparkles, Copy, Check, Loader2 } from "lucide-react";

export default function Home() {
  const [activeTab, setActiveTab] = useState("reply");
  
  return (
    <div className="min-h-screen w-full flex flex-col items-center justify-center p-4 py-12 md:p-8">
      <div className="w-full max-w-2xl space-y-8 animate-in fade-in slide-in-from-bottom-4 duration-500">
        
        {/* Header */}
        <div className="text-center space-y-4">
          <div className="inline-flex items-center justify-center p-3 bg-foreground text-background rounded-2xl shadow-sm mb-4 transform -rotate-2 hover:rotate-0 transition-transform">
            <Sparkles className="w-8 h-8 text-primary" />
          </div>
          <h1 className="text-5xl md:text-6xl font-bold text-foreground">
            TikTok <span className="text-transparent bg-clip-text bg-gradient-to-r from-primary to-secondary">Bot</span>
          </h1>
          <p className="text-lg text-muted-foreground font-medium max-w-md mx-auto">
            Your AI co-creator. Reply faster, write better captions, and find trending ideas.
          </p>
        </div>

        {/* Main Interface */}
        <Card className="border-4 border-foreground shadow-[0_8px_0_0_hsl(var(--foreground))] rounded-3xl overflow-hidden bg-card/50 backdrop-blur-xl">
          <Tabs value={activeTab} onValueChange={setActiveTab} className="w-full">
            <div className="p-4 md:p-6 pb-0">
              <TabsList className="grid w-full grid-cols-3 h-14 bg-muted/50 rounded-2xl p-1 border-2 border-transparent">
                <TabsTrigger value="reply" className="rounded-xl font-bold text-sm md:text-base data-[state=active]:bg-primary data-[state=active]:text-primary-foreground data-[state=active]:shadow-sm transition-all">
                  <MessageSquare className="w-4 h-4 mr-2" />
                  <span className="hidden sm:inline">Répondre</span>
                </TabsTrigger>
                <TabsTrigger value="caption" className="rounded-xl font-bold text-sm md:text-base data-[state=active]:bg-secondary data-[state=active]:text-secondary-foreground data-[state=active]:shadow-sm transition-all">
                  <Hash className="w-4 h-4 mr-2" />
                  <span className="hidden sm:inline">Légende</span>
                </TabsTrigger>
                <TabsTrigger value="trends" className="rounded-xl font-bold text-sm md:text-base data-[state=active]:bg-foreground data-[state=active]:text-background data-[state=active]:shadow-sm transition-all">
                  <Flame className="w-4 h-4 mr-2" />
                  <span className="hidden sm:inline">Tendance</span>
                </TabsTrigger>
              </TabsList>
            </div>

            <div className="p-4 md:p-6">
              <TabsContent value="reply" className="mt-0 outline-none">
                <ReplyMode />
              </TabsContent>
              <TabsContent value="caption" className="mt-0 outline-none">
                <CaptionMode />
              </TabsContent>
              <TabsContent value="trends" className="mt-0 outline-none">
                <TrendsMode />
              </TabsContent>
            </div>
          </Tabs>
        </Card>
      </div>
    </div>
  );
}

function ReplyMode() {
  const [comment, setComment] = useState("");
  const { toast } = useToast();
  const replyMutation = useReplyToComment();

  const handleGenerate = () => {
    if (!comment.trim()) return;
    replyMutation.mutate(
      { data: { comment } },
      {
        onError: () => {
          toast({ title: "Error", description: "Failed to generate reply", variant: "destructive" });
        }
      }
    );
  };

  return (
    <div className="space-y-6">
      <div className="space-y-3">
        <label className="text-sm font-bold text-foreground ml-1">Paste a comment to reply to</label>
        <Textarea
          placeholder="e.g. This video is so helpful, thanks!"
          className="min-h-[120px] text-lg rounded-2xl border-2 border-muted-foreground/20 focus-visible:border-primary focus-visible:ring-primary/20 bg-background/50 resize-none p-4"
          value={comment}
          onChange={(e) => setComment(e.target.value)}
        />
      </div>
      
      <Button 
        className="w-full h-14 text-lg font-bold rounded-2xl bg-primary text-primary-foreground hover:bg-primary/90 border-2 border-foreground shadow-[0_4px_0_0_hsl(var(--foreground))] hover:translate-y-[2px] hover:shadow-[0_2px_0_0_hsl(var(--foreground))] transition-all"
        onClick={handleGenerate}
        disabled={!comment.trim() || replyMutation.isPending}
      >
        {replyMutation.isPending ? <Loader2 className="w-6 h-6 animate-spin" /> : "Generate Reply"}
      </Button>

      {replyMutation.data && (
        <ResultCard text={replyMutation.data.text} label="Suggested Reply" colorClass="bg-primary/10 border-primary" />
      )}
    </div>
  );
}

function CaptionMode() {
  const [idea, setIdea] = useState("");
  const { toast } = useToast();
  const captionMutation = useGenerateCaption();

  const handleGenerate = () => {
    if (!idea.trim()) return;
    captionMutation.mutate(
      { data: { idea } },
      {
        onError: () => {
          toast({ title: "Error", description: "Failed to generate caption", variant: "destructive" });
        }
      }
    );
  };

  return (
    <div className="space-y-6">
      <div className="space-y-3">
        <label className="text-sm font-bold text-foreground ml-1">What is your video about?</label>
        <Textarea
          placeholder="e.g. A day in the life of a design engineer in Paris"
          className="min-h-[120px] text-lg rounded-2xl border-2 border-muted-foreground/20 focus-visible:border-secondary focus-visible:ring-secondary/20 bg-background/50 resize-none p-4"
          value={idea}
          onChange={(e) => setIdea(e.target.value)}
        />
      </div>
      
      <Button 
        className="w-full h-14 text-lg font-bold rounded-2xl bg-secondary text-secondary-foreground hover:bg-secondary/90 border-2 border-foreground shadow-[0_4px_0_0_hsl(var(--foreground))] hover:translate-y-[2px] hover:shadow-[0_2px_0_0_hsl(var(--foreground))] transition-all"
        onClick={handleGenerate}
        disabled={!idea.trim() || captionMutation.isPending}
      >
        {captionMutation.isPending ? <Loader2 className="w-6 h-6 animate-spin" /> : "Generate Caption"}
      </Button>

      {captionMutation.data && (
        <ResultCard text={captionMutation.data.text} label="Your Caption" colorClass="bg-secondary/10 border-secondary" />
      )}
    </div>
  );
}

function TrendsMode() {
  const [topic, setTopic] = useState("");
  const { toast } = useToast();
  const trendsMutation = useGenerateIdeas();

  const handleGenerate = () => {
    if (!topic.trim()) return;
    trendsMutation.mutate(
      { data: { topic } },
      {
        onError: () => {
          toast({ title: "Error", description: "Failed to fetch trends", variant: "destructive" });
        }
      }
    );
  };

  return (
    <div className="space-y-6">
      <div className="space-y-3">
        <label className="text-sm font-bold text-foreground ml-1">Enter a niche or topic</label>
        <Input
          placeholder="e.g. Tech, Fashion, Cooking..."
          className="h-14 text-lg rounded-2xl border-2 border-muted-foreground/20 focus-visible:border-foreground focus-visible:ring-foreground/20 bg-background/50 px-4"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleGenerate()}
        />
      </div>
      
      <Button 
        className="w-full h-14 text-lg font-bold rounded-2xl bg-foreground text-background hover:bg-foreground/90 border-2 border-foreground shadow-[0_4px_0_0_hsl(var(--foreground))] hover:translate-y-[2px] hover:shadow-[0_2px_0_0_hsl(var(--foreground))] transition-all"
        onClick={handleGenerate}
        disabled={!topic.trim() || trendsMutation.isPending}
      >
        {trendsMutation.isPending ? <Loader2 className="w-6 h-6 animate-spin text-background" /> : "Discover Trends"}
      </Button>

      {trendsMutation.data && (
        <ResultCard text={trendsMutation.data.text} label="Trending Ideas" colorClass="bg-muted border-foreground/20" />
      )}
    </div>
  );
}

function ResultCard({ text, label, colorClass }: { text: string, label: string, colorClass: string }) {
  const [copied, setCopied] = useState(false);
  const { toast } = useToast();

  const handleCopy = () => {
    navigator.clipboard.writeText(text);
    setCopied(true);
    toast({ title: "Copied to clipboard" });
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className={`mt-8 p-6 rounded-3xl border-2 ${colorClass} animate-in fade-in slide-in-from-top-4 relative group`}>
      <div className="flex items-center justify-between mb-3">
        <span className="text-xs font-bold uppercase tracking-wider text-muted-foreground">{label}</span>
        <Button 
          variant="ghost" 
          size="icon" 
          onClick={handleCopy}
          className="h-8 w-8 rounded-full hover:bg-background/50"
          data-testid={`btn-copy-${label.toLowerCase().replace(' ', '-')}`}
        >
          {copied ? <Check className="w-4 h-4 text-green-600" /> : <Copy className="w-4 h-4" />}
        </Button>
      </div>
      <div className="whitespace-pre-wrap font-medium text-foreground text-lg leading-relaxed">
        {text}
      </div>
    </div>
  );
}
