<script>
  import { Streamlit } from "streamlit-component-lib";

  export let imageUrls = [];
  export let height = 200;

  // Called when component loads
  Streamlit.setFrameHeight();

  // Listen for props from Streamlit
  $: Streamlit.setFrameHeight();
</script>

<style>
  .carousel {
    display: flex;
    overflow-x: auto;
    gap: 10px;
    padding: 10px;
  }

  img {
    border-radius: 8px;
  }
</style>

<div class="carousel">
  {#each imageUrls as url}
    <img src={url} height={height} alt="Movie poster" />
  {/each}
</div>