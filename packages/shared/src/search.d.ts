export interface CitedSnippet {
    title: string;
    url: string;
    content: string;
    relevanceScore?: number;
}
export interface SearchOptions {
    numResults?: number;
    lang?: string;
}
/**
 * Search the web using Hugging Face-powered search
 * @param query The search query
 * @param opts Search options
 * @returns Array of cited snippets
 */
export declare function search(query: string, opts?: SearchOptions): Promise<CitedSnippet[]>;
