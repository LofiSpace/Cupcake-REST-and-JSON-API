$(document).ready(function() {
    //Display a cupcake in the list
  function addCupcakeToList(cupcake) {
      const $li = $(`
          <li>${cupcake.flavor} / ${cupcake.size} / ${cupcake.rating}
              <img src="${cupcake.image}" width="50">
          </li>
      `);
      $('#cupcake-list').append($li);
  }
  //Load all cupcakes from API
  async function loadCupcakes() {
      const res = await axios.get('/api/cupcakes');
      for (let cupcake of res.data.cupcakes) {
          addCupcakeToList(cupcake);
      }
  }

  loadCupcakes();

    //Handle form submission
  $('#new-cupcake-form').on('submit', async function(evt) {
      evt.preventDefault();

      const flavor = $('input[name="flavor"]').val();
      const size = $('input[name="size"]').val();
      const rating = $('input[name="rating"]').val();
      const image = $('input[name="image"]').val();

      const newCupcakeData = { flavor, size, rating, image };

      const res = await axios.post('/api/cupcakes', newCupcakeData);

      // Add the new cupcake to the list
      addCupcakeToList(res.data.cupcake);
      
      this.reset();
  });

});