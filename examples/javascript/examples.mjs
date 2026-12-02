// Run:  ESTATS_API_KEY="est_..." node examples.mjs
import { Estats, EstatsError } from './estats.mjs';

const estats = new Estats();
const show = (title, value) => console.log(`\n=== ${title} ===\n${JSON.stringify(value, null, 2).slice(0, 1500)}`);

try {
  // Keyword research
  show('Keyword research', await estats.run('keyword_research', { keyword: 'personalized necklace' }));
  show('Trending now', await estats.run('trending_keywords', { contains: 'christmas', limit: 10 }));

  // Listing SEO
  show('SEO set', await estats.run('generate_seo_meta', { product: 'minimalist gold bar necklace with initials' }));

  // Competitors
  show('Top shops', await estats.run('find_competitor_shops', { query: 'leather wallet', sort_by: 'sales', limit: 5 }));

  // Images: generate without SynthID (waits and polls until done)
  const batch = await estats.runUntilDone('generate_image', 'get_generated_images', 'batch_id', {
    prompt: 'A wooden coat rack in a bright Scandinavian hallway, product photo',
    count: 1,
    remove_synthid: true,
  });
  for (const image of batch.images) console.log(image.status, image.download_url, 'SynthID:', image.synthid);

  // Remove SynthID from a local file (or pass { image: 'https://...' })
  // const clean = await estats.runUntilDone('remove_synthid', 'check_synthid_removal', 'task_id',
  //   { image_base64: await Estats.imageBase64('./photo.png') });

  show('Usage left', await estats.run('get_usage'));
} catch (err) {
  if (err instanceof EstatsError) console.error(`eStats error (${err.status} ${err.code}): ${err.message}`);
  else throw err;
  process.exitCode = 1;
}
